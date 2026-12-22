# Performance and scaling

Read this for out-of-memory errors, slow training, memory and time estimates, mixed precision, compilation, or several GPUs. Distributed and compile APIs change often: open the documentation for the installed version before writing that code.

## 1. Estimate before you rent

**Training memory**, float32 weights and AdamW, per parameter: 4 bytes weight + 4 gradient + 8 optimiser state = **16 bytes**, plus activations. Autocast to bfloat16 shrinks activations, not this figure.

| Parameters | Weights only, 16-bit (inference) | Full training with AdamW, before activations |
|---|---|---|
| 100 million | 0.2 GB | 1.6 GB |
| 1 billion | 2 GB | 16 GB |
| 7 billion | 14 GB | 112 GB |

So a 7-billion-parameter model does not train fully on one 24 GB card. Freeze most of it (LoRA), quantise the frozen part, or shard it over several cards.

Activations grow with batch × length or pixel count × depth; doubling the image side quadruples them. Do not guess: at each of two batch sizes run one full step, call `torch.cuda.reset_peak_memory_stats()`, run a second, and read `torch.cuda.max_memory_allocated()`. The second step matters because AdamW creates its state only at the end of the first. Extrapolate the line and leave 10 to 15% for fragmentation.

**Time:** measure steps per second over 200 steps after warm-up. Hours = steps ÷ rate ÷ 3600. Cost = hours × GPUs × price. Look up the current price; show the arithmetic.

## 2. Out of memory: in this order

1. Something is being kept: `losses.append(loss)` retains every graph. Use `loss.item()` or `loss.detach()`. In evaluation use `inference_mode`: without it activations are kept for a backward pass that never comes, and stored outputs keep their whole graph.
2. Autocast to bfloat16.
3. Smaller batch with gradient accumulation.
4. Shorter sequences or lower resolution; group samples by length.
5. Activation checkpointing, also called gradient checkpointing (recompute instead of store): much less memory, noticeably slower steps.
6. Memory-efficient attention through `scaled_dot_product_attention`.
7. Fewer trainable parameters: freeze, LoRA, 8-bit optimiser.
8. Sharding across GPUs.

Memory that grows steadily over steps is a leak (case 1). Memory that fails at one random step is usually one very long sample.

## 3. Find the bottleneck

```python
from torch.profiler import ProfilerActivity, profile, schedule

acts = [ProfilerActivity.CPU] + ([ProfilerActivity.CUDA] if torch.cuda.is_available() else [])
with profile(activities=acts, schedule=schedule(wait=5, warmup=3, active=5, repeat=1)) as prof:
    for step, batch in zip(range(13), loader):        # needs at least 13 batches
        train_step(batch)
        prof.step()
print(prof.key_averages().table(sort_by="self_cpu_time_total", row_limit=15))   # data loading, waiting
if torch.cuda.is_available():
    print(prof.key_averages().table(sort_by="self_device_time_total", row_limit=15))
```

Faster first test: **train on one cached batch in a loop.** Much higher throughput than normal means the data pipeline is the limit, and no GPU change will help.

- **Data limited:** more workers, `pin_memory=True`, `persistent_workers=True`, decode smaller images, store pre-resized data, pack many small files into shards, move augmentation to the GPU.
- **Compute limited:** autocast, `torch.compile`, larger batch, fused optimiser (`AdamW(..., fused=True)`), fast attention, `torch.set_float32_matmul_precision("high")` for parts still in float32, `channels_last` memory format for convolutional networks.
- **Hidden synchronisation:** `.item()`, `print(tensor)`, and `if tensor > 0` in the loop force the CPU to wait for the GPU. Log every N steps.
- GPU timing without `torch.cuda.synchronize()` measures how fast work was queued, not done.
- A high "GPU utilisation" figure only says that something was running. Samples per second is the number to improve.

## 4. torch.compile

Add `model = torch.compile(model)` after the model works without it. The first steps are slow. Changing input shapes cause recompilation: pad to a few fixed sizes. Data-dependent Python control flow causes graph breaks. Save the original model's weights (`getattr(model, "_orig_mod", model).state_dict()`), or the names will not match later. Keep a switch to turn it off when debugging, compare the loss curve with the uncompiled run, and keep it only if the measured gain is real.

## 5. Several GPUs

| Situation | Use |
|---|---|
| Model and optimiser fit on one GPU | `DistributedDataParallel` (DDP) |
| They do not fit | Sharding: FSDP2 (`fully_shard`) or DeepSpeed |
| Very large models | Combinations of tensor, pipeline, and data parallelism through an established library |

Use a library (Accelerate, Lightning, TorchTitan, or similar) unless there is a reason not to. The old `nn.DataParallel` is not a good choice for new work.

**DDP checklist**

- Launch with `torchrun`; one process per GPU. Bind each one first: `torch.cuda.set_device(int(os.environ["LOCAL_RANK"]))`, and pass `device_ids=[local_rank]` to DDP. Otherwise every process lands on GPU 0.
- `DistributedSampler`, and call `sampler.set_epoch(epoch)` every epoch, or every epoch has the same order.
- Effective batch = per-GPU batch × GPUs × accumulation. Revisit the learning rate.
- Metrics: sum numerators and counts across processes with `all_reduce`, then divide. `DistributedSampler` pads with repeated samples; for an exact figure give each rank `Subset(data, range(rank, len(data), world_size))` and run the unwrapped `model.module`. Evaluating on rank 0 alone makes the others wait, and a long wait ends in a timeout.
- Save `model.module.state_dict()` from rank 0 only; put a barrier before others read it, and load with `map_location="cpu"` or the rank's own GPU.
- Use `no_sync()` for accumulation steps that do not update.
- A hang usually means the ranks took different paths: one crashed, one had fewer batches, or one skipped a collective call. Look at the logs of **all** ranks.
- Convert BatchNorm to SyncBatchNorm if per-GPU batches are small.

**FSDP2 order of operations** (verify against the current tutorial): build the model, on the `meta` device if a full copy per process would not fit; apply `fully_shard` to each large block, then to the root; if it was built on `meta`, call `to_empty(device="cuda")` and load or initialise the weights; **then** create the optimiser, so that it holds the sharded parameters. Set precision with its mixed precision policy rather than wrapping everything in autocast. `clip_grad_norm_` works on the sharded parameters. Save with the distributed checkpoint API, and test loading before the long run.

## 6. Scaling honestly

Two GPUs never give exactly twice the speed. Report scaling efficiency = speed on N ÷ (N × speed on 1). Under about 70%, look at communication and data loading before adding more. Larger effective batches also need more samples to reach the same quality at some point, so measure **time to target quality**, not only samples per second.

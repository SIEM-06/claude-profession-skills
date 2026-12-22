# Models, fine-tuning, serving, and cost

Read this when choosing a model, deciding on or running a fine-tune, hosting a model, or reducing cost and latency.

## 1. Choosing a model

1. Filter by hard limits: data rules and region, languages, modalities, context size, budget, licence.
2. Shortlist three: a strong one, a mid-size one, a small or open-weight one.
3. Run **your** evals. Public leaderboards help to shortlist, not to decide.
4. Take the cheapest that clears the bar with some margin. Record why, and when to look again.

| | API model | Self-hosted open weights |
|---|---|---|
| Best when | Highest capability, fast start, uneven load | Strict data rules, steady high volume, custom weights, offline |
| You pay | Per token | Per GPU hour, busy or idle, plus the people on call |
| Risks | Price and version changes, outages, terms | Security, upgrades, capacity, quality gap |

Read the licence of open weights: some restrict commercial use, user numbers, or training other models. "Open" is not a licence.

**Break-even volume** (million tokens per month) = fixed monthly cost (GPUs, share of on-call work) ÷ API price per million, blended at **your** ratio of input to output and **after** cache and batch discounts. Count the GPUs for the busiest hour at your latency limit, plus a spare for failures and deployments. The peak is often 3 to 10 times the average, so sizing by the monthly average makes self-hosting look several times cheaper than it is. An idle GPU is the most expensive token there is.

## 2. Should you fine-tune?

Good reasons: consistent style or format that examples cannot hold; a narrow task where a small tuned model replaces a big one; domain labels; lower latency.
Poor reasons: adding facts that change (use retrieval), fixing a vague prompt, "to make it ours".

Preconditions: an eval set, a measured prompt baseline, and several hundred to a few thousand **excellent** examples. Quality beats count: 500 checked examples usually beat 10,000 scraped ones.

| Method | Data | For |
|---|---|---|
| SFT (supervised) | Input and ideal output | Format, style, narrow tasks |
| DPO and relatives | Preferred and rejected answer | Tone, helpfulness, reducing a habit |
| Reinforcement with a grader (such as GRPO) | Tasks with a checkable result | Reasoning, code; the grader will be exploited if it has holes |
| Distillation | Strong model's outputs | Cheap small model; check the provider's terms |
| Continued pretraining | Large raw corpus | New language or jargon; rarely needed |

**LoRA first.** It trains small added matrices, needs far less memory, and gives a small file. QLoRA also quantises the frozen base. Full fine-tuning only when LoRA measurably falls short.

```python
from datasets import Dataset
from peft import LoraConfig
from trl import SFTConfig, SFTTrainer

rows = Dataset.from_list([{                     # your data; in this format only the completion is learned
    "prompt": [{"role": "user", "content": "..."}],
    "completion": [{"role": "assistant", "content": "..."}]}])

trainer = SFTTrainer(
    model=MODEL_ID,                         # a chat model whose licence allows this
    args=SFTConfig(
        output_dir="out", num_train_epochs=2, learning_rate=1e-4,
        per_device_train_batch_size=2, gradient_accumulation_steps=8,
        max_length=2048, eval_strategy="epoch", save_strategy="epoch", report_to="none",
    ),
    train_dataset=rows, eval_dataset=valid_rows,
    peft_config=LoraConfig(r=16, lora_alpha=32, lora_dropout=0.05,
                           target_modules="all-linear", task_type="CAUSAL_LM"),
)
trainer.train()
```

Run with TRL 1.20 on a tiny model. Check argument names against your version; they have been renamed several times. This version turns bfloat16 on by default, so a dry run on a CPU needs `use_cpu=True`. Then the usual failures:

- **Wrong chat template** between training and serving. Print one fully rendered training example, with special tokens, and compare it with what the server sends.
- Loss computed on the user's text when only the answer should be learned. That is what plain `messages` data does by default. Use prompt and completion as above, or `assistant_only_loss=True` for conversations with several turns; it needs a chat template with `{% generation %}` markers, which TRL adds only for the model families it knows.
- No end-of-turn token learned: the model never stops.
- Test cases, or paraphrases of them, in the training data.
- **Regression elsewhere.** Test general ability and safety behaviour before and after; fine-tuning can weaken refusals.

## 3. Serving open weights

Use an inference engine (vLLM, SGLang, TensorRT-LLM; llama.cpp or similar for local use), not a hand-written loop. What it gives you: continuous batching, paged memory for the KV cache, prefix caching, streaming, an OpenAI-compatible endpoint.

**Memory:** weights + KV cache + overhead.

```text
weights  = parameters × bytes per parameter      (8B at 4-bit ≈ 4 GB, at 16-bit ≈ 16 GB)
KV cache = 2 × layers × kv_heads × head_dim × bytes × tokens held at once
```

Example: 32 layers, 8 KV heads, head size 128, 16-bit: 2 × 32 × 8 × 128 × 2 = 131,072 bytes, 128 KiB per token. 20 users with 8,000 tokens each: about 21 GB, more than the weights. Context length and concurrency, not only model size, decide the GPU.

**Measure under realistic load:** time to first token, time per output token, requests per second at your latency limit, at several concurrency levels, with real prompt lengths.

**Options:** quantised weights (rerun evals, especially for your languages), prefix caching (large gain with a shared system prompt), speculative decoding (faster generation for one stream, less useful on a full server), several GPUs for a model that does not fit.

## 4. Cutting cost and delay

1. **Measure by feature:** calls per task, input and output tokens, cache hits. One feature usually dominates.
2. Shorten the input: fewer, better passages, trimmed history and tool results.
3. Shorten the output: ask for less; output tokens usually cost several times more than input.
4. **Reasoning effort:** set it per task and test the lowest level that passes the evals; reasoning tokens are usually billed as output.
5. **Prompt caching:** stable prefix first; no timestamps or user names in it. Check hit rate in the usage data.
6. **Route:** small model for easy cases, escalate on low confidence or a failed check. Include the cost of escalation.
7. Batch interfaces for work that can wait, often with a sizeable discount.
8. Cache whole answers for identical questions; be careful with "similar" ones, and never share across users with different rights.
9. Stream, and run independent calls in parallel. Perceived speed counts.
10. Fine-tune a small model once volume pays for it.

**Example.** 30,000 requests a month, 6,000 input and 400 output tokens, at 3 and 15 per million (illustrative prices, not a quote): input 180M × 3 = 540, output 12M × 15 = 180, total 720. Halving the retrieved context to 3,500 input tokens: 315 + 180 = 495. Now caching or a smaller model comes on top.

## 5. Changing models safely

New versions behave differently even when better. Freeze the current results, run the full evals on the new one, compare case by case, adapt the prompt (old workarounds may now hurt), release to a small share, keep the way back. Put model IDs in configuration and note the provider's retirement dates.

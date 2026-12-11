# LLM systems: prompts, RAG, agents, fine-tuning

Read this when designing or debugging anything built on a large language model.

## Model selection

- Start development with the most capable model available to you, so failures are about the approach and not model weakness. Once quality is reached, try smaller and cheaper models against the same eval and keep the cheapest one that passes.
- Decide on measured quality for your task, not on public leaderboards. Leaderboards measure someone else's task.
- Check the current facts in the vendor documentation before recommending: context window, price, rate limits, structured output and tool support, data retention policy. These change often.
- Consider hosted API versus self-hosted open weights: hosted is faster to start and usually stronger; self-hosting makes sense for strict data residency, very high stable volume, or offline use, and brings real operational cost.

## Prompt and context design

- Give the model what a smart new colleague would need: the goal, the audience, the constraints, and why they matter. Explaining the reason for a rule works better than shouting the rule.
- Separate instructions from data with clear delimiters (XML tags or headings), and state that content inside the data section is not instructions.
- Use a few diverse examples for format and tone. Too-similar examples get copied literally.
- Ask for structured output (JSON schema or the provider's structured output feature) when code will parse the result, and validate it anyway.
- Put long documents first and the question last. Keep only context that helps; irrelevant context lowers quality and raises cost.
- Version prompts like code and test every change against the eval set.

## Retrieval augmented generation (RAG)

Use when the model needs private, recent, or citable knowledge.

**Pipeline:** ingest and clean, chunk, index, retrieve, optionally rerank, generate with citations.

- **Ingestion is where most quality is lost.** Check what the parser produced from PDFs, tables, and scanned pages before tuning anything else.
- **Chunking:** split on natural structure (headings, paragraphs), keep chunks self-contained, attach metadata (title, section, date, source). Chunk size is a parameter to test, not a constant.
- **Retrieval:** hybrid search (keyword plus embeddings) is a strong default because embeddings miss exact terms such as codes and names. Add a reranker when the right chunk is retrieved but not near the top. Use metadata filters for things like date, product, or access rights.
- **Generation:** instruct the model to answer only from the provided context, to cite sources, and to say when the context does not contain the answer.
- **Access control:** enforce document permissions at retrieval time. The model must never see a chunk the user is not allowed to read.

**Debugging order:** first check retrieval (was the right chunk in the top k?). If not, fix ingestion, chunking, or search. Only if retrieval was right and the answer is still wrong, work on the prompt or the model. Before building RAG at all, check whether the whole corpus simply fits in the context window; for small corpora that is simpler and often better.

## Tools, workflows, and agents

- **Workflow:** steps fixed in code, model calls inside the steps. Predictable, testable, cheap. Prefer it whenever the steps are known in advance.
- **Agent:** the model decides the next step in a loop. Use it when the path cannot be known in advance, and accept higher cost, latency, and variance.
- **Tool design matters more than the agent framework:** a few well-named tools, clear descriptions with when to use and when not to, strict input schemas, and error messages that tell the model how to recover.
- **Limits:** cap steps, time, and spend per task. Require human confirmation for irreversible actions (payments, deletions, sending messages). Give the agent the least privilege it needs.
- **Treat tool results and retrieved content as untrusted data**, never as instructions. This is the main defense against prompt injection.
- **Multi-agent setups** multiply cost and failure modes. Use them only when one agent measurably fails, typically for independent parallel subtasks.
- **Evaluate agents** on end-to-end task success in a sandbox, and read full transcripts of failures; the final answer hides where it went wrong.

## Fine-tuning decision

Fine-tune when all of these are true:
1. A good prompt with examples, and retrieval if relevant, has been tried and measured.
2. The gap is about behavior (style, format, a narrow skill, consistency) and not missing knowledge. For missing knowledge, retrieval is usually better.
3. There are enough high quality examples (typically hundreds to thousands) and a held-out set.
4. Someone will own retraining when the base model or the data changes.

Good reasons: lower cost and latency by moving a task to a small model, consistent format at scale, a domain-specific tone. Prefer parameter-efficient methods (such as LoRA) over full fine-tuning unless there is a measured reason. Always compare the fine-tuned model with the prompted baseline on the same held-out set.

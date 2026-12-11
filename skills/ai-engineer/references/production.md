# Production: cost, latency, reliability, monitoring, security

Read this before calling an AI system done, or when the question is about deployment, cost, speed, or safety in production.

## Cost

Estimate early, with the arithmetic shown:

`cost per request = input tokens x input price + output tokens x output price` then `x requests per day`.

Look up current prices; do not quote them from memory. Levers, roughly in order of effort:
1. Shorter context: retrieve less, trim history, remove boilerplate.
2. Prompt caching for repeated prefixes, where the provider supports it.
3. Smaller model for easy requests, larger only for hard ones (routing), verified on the eval.
4. Batch or asynchronous processing for work that is not interactive.
5. Caching whole responses for repeated identical questions.
6. Fine-tuning a small model, once the task is stable.

## Latency

- Measure p50 and p95, and time to first token for interactive use.
- Output length dominates generation time: ask for concise output and cap max tokens.
- Stream responses to users. Run independent calls in parallel. Avoid chains of sequential model calls when one call can do the job.
- Set timeouts and decide what the user sees when they fire.

## Reliability

- Validate every model output that code depends on (schema, ranges, allowed values) and decide the failure path: retry, fallback model, or a safe default.
- Retries with backoff for rate limits and transient errors; make side effects idempotent so a retry cannot send or charge twice.
- Pin model versions. A silent model update is a deployment you did not test; rerun the eval before switching.
- Keep a rollback path for prompts and models, the same as for code.

## Monitoring

Log, with privacy in mind: inputs, outputs, model and prompt version, tokens, latency, errors, tool calls, and user feedback. Then watch:
- **Operational:** error rate, latency, cost per day.
- **Quality:** sampled outputs scored by a judge or a human, user feedback, rate of refusals and fallbacks.
- **Drift:** change in the kinds of inputs over time, and for classic ML, feature and prediction distributions.

Feed interesting production failures back into the eval set. This loop is what keeps the system improving after launch.

## Security and safety

- **Prompt injection:** any text the model reads (web pages, documents, emails, tool results) can contain instructions. Keep untrusted content clearly separated, never give the model more privilege than the least trusted input deserves, and require confirmation for consequential actions.
- **Data leakage:** keep secrets and other users' data out of prompts. Enforce access control in retrieval. Do not log sensitive data in plain text.
- **Output handling:** treat model output as untrusted input to the next system. Never execute generated code or SQL outside a sandbox or without validation.
- **Abuse and limits:** rate limits and spend caps per user and per key.
- **Privacy and compliance:** know where data is sent and stored, the provider's retention and training policy, and which regulations apply (for example GDPR or KVKK for personal data, the EU AI Act for certain use cases). Flag these for qualified legal review rather than giving a legal opinion.
- **High-stakes domains** (health, legal, finance, hiring): keep a human in the decision, show sources, and make the system's limits visible to its users.

## Launch checklist

- [ ] Eval set exists, is versioned, and the bar is met on held-out data
- [ ] Cost per request and per month estimated
- [ ] p95 latency measured under realistic load
- [ ] Output validation, timeouts, retries, and fallbacks in place
- [ ] Model and prompt versions pinned; rollback tested
- [ ] Logging and dashboards live; alerts on errors and cost
- [ ] Prompt injection and data leakage reviewed
- [ ] Human review for irreversible or high-stakes actions
- [ ] Gradual rollout plan (internal, small percentage, everyone)

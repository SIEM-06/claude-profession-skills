# LLM applications in production, security, and governance

Read this when operating an application built on language models, or when access, audit, and regulation matter.

## 1. What is different with LLM applications

| Classic model | LLM application |
|---|---|
| Version = model file | Version = prompt + model ID + parameters + tools + index + guardrails, as **one release** |
| Fixed cost per call | Cost varies by tokens; one loop can cost a hundred times the median |
| Numeric metric | Evals with code checks, judges, people |
| You control updates | The provider changes and retires models |
| Bad input gives a bad score | Bad input can give an **action** |

**Release unit:**

```yaml
release: support-assistant-2.7.0
prompt: prompts/support/answer.md@4f2c1e9
model: <provider model id, pinned>
params: {max_output_tokens: 800}
tools: [search_kb@3, get_order@2]
index: kb-2026-01-14            # build id, with embedding model
evals: {suite: support-v9, passed: 188, total: 200, critical_failures: 0}
rollback_to: support-assistant-2.6.3
```

**CI for prompts:** a small, fast eval set on every change to prompt, tool, or model; the full one before release. Outputs vary, so gate on pass rate with a tolerance, plus zero failures in a critical set run several times. Budget the eval cost, and save results per case so that changes can be read.

## 2. Traces

One trace per user request, one span per step (retrieval, model call, tool, guardrail), with: versions, model, tokens in, out and cached, cost, latency, time to first token, status, retrieved IDs, tool name, and final outcome. Prefer the OpenTelemetry conventions for generative AI where your tools support them, so that you can change vendor; these conventions are still developing, so check their status.

Content is sensitive: store prompts and answers only with a purpose, redact first, restrict who can read, and delete on a schedule. The metrics above can be kept longer.

**Dashboard:** cost per resolved task, latency percentiles, error and retry rate, fallback rate, format failures, empty retrievals, refusal rate, thumbs down, handover to a person, judge score on a random sample.

## 3. Reliability and cost controls

- Limits per user, per tenant, per day, and per request (tokens, steps). Alert on the rate of spending, not only on the monthly total.
- Provider limits: queue or shed, honour the retry-after value, keep batch work away from the live quota.
- The large savings: prompt caching, a cap on output and reasoning, routing easy requests to a smaller model, batch interfaces for work that can wait. Follow the cache hit rate like any other metric. Details are in the `llm-genai-engineer` skill.
- Self-hosted model: plan capacity in tokens per second at your latency limit, scale on queue length and time to first token, and use an inference engine with continuous batching.
- Second provider or model as fallback: it needs **its own prompt and eval results**, otherwise the fallback is a new incident.
- A kill switch for each tool that writes, and one for the whole feature.
- Calendar entry for every model retirement date.

## 4. Security of the ML system

- Model files can run code: load only from your own registry, prefer safe formats, scan, verify hash or signature.
- Separate accounts for training, deployment, and serving. The serving account cannot write to the registry.
- Production data in notebooks: masked or time-limited, logged access.
- Endpoints: authentication, rate limits, input size limits. Open inference endpoints and open notebook servers are found within hours.
- Pin and scan dependencies and base images.
- Training data that users can influence can be poisoned: limit the weight of any one source, and watch for sudden growth.
- **Retrieval:** apply the caller's customer and document rights inside the search query. A prompt cannot hide what the model has already received.
- **Tools:** treat user text, documents, and tool results as untrusted. Run tools with the calling user's rights, never a shared administrator key, check arguments in code, and have a person approve what cannot be undone.
- **Model providers:** check their terms on storage and training before sending customer data, remove secrets and personal data first, and restrict which addresses the system can reach.

## 5. Records

For each production model: owner, purpose, risk class, data sources and legal basis, model card, evaluation including subgroups, approver, release history, monitoring, incident history, retirement plan. Generate what you can from the pipeline; hand-written records go stale.

**Changing or retiring:** list consumers from access logs, announce, run in parallel, stop, keep artifact and records as long as audit requires, delete data that should no longer exist.

## 6. Regulation

Rules depend on country, sector, and use. Do not state the legal position from memory: name the topic, look up the current official text, and send decisions to counsel.

- **EU AI Act:** duties follow the use (prohibited, high-risk, transparency, general-purpose models). The dates for high-risk systems were moved by the 2026 amendments ("Digital Omnibus"); secondary sources give 2 December 2027 for stand-alone and 2 August 2028 for product-embedded high-risk systems. Verify in the Official Journal before planning.
- **Data protection** (GDPR, KVKK in Türkiye, and others): legal basis, minimisation, deletion including training sets and logs, automated decisions, transfers abroad.
- **Sector rules** such as model risk management in banking, medical device rules, and product safety.

What helps under all of them: traceability, human oversight that has time and authority to disagree, documented evaluation, logging, and incident handling.

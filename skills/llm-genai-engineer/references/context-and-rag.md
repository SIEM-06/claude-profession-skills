# Prompts, context, and retrieval

Read this when writing prompts, deciding what goes into the context, or building and repairing RAG.

## 1. A prompt that holds up

```text
<role and goal>        One or two sentences: who, for whom, what good looks like
<context>              Stable facts the model cannot know: product, audience, definitions
<rules>                Only rules that matter, each with its reason
<examples>             2 to 5 varied ones, including a refusal and an edge case
<output>               Exact format; what to do when information is missing
--- everything above stays identical between requests, so it can be cached ---
<situation>            Date, user's plan, language
<sources>              Documents with id, title, date, clearly delimited
<task>                 The user's input, last, clearly marked as data
```

- Say what to do, not only what to avoid. Give the reason: the model handles unlisted cases better.
- Provide the exit: "If the sources do not contain the answer, say so and name what is missing." Without it, the model fills the gap.
- Examples teach more strongly than instructions, including their accidental patterns (length, tone, always the same label). Vary them.
- When two rules can conflict, state which wins.
- Stable parts first, variable parts last: this makes prompt caching work.
- Remove a rule and rerun the evals. Prompts collect dead instructions.
- Need reasoning? Use the model's own reasoning mode or leave room to think before the final answer, and keep thinking apart from the output that code reads.

**Structured output:** use the vendor's schema or tool mode, or constrained decoding on self-hosted models. A schema guarantees the **shape, not the truth**. Validate values: does this ID exist, does the total match the lines, is the date possible? **Check the stop reason on every call:** output cut off at the token limit is a frequent cause of broken JSON, and reasoning tokens count towards that limit. Add a field for "not found", or the model must invent something to satisfy a required field.

## 2. Context is a budget

- More text can make answers worse. Relevant facts get lost among similar ones, and cost grows with every turn.
- Long conversations: keep the recent turns, summarise older ones with decisions and open points preserved, store durable facts outside and fetch them when needed.
- Tool results: return the needed fields, not the whole record.
- When something must not be forgotten (a safety rule, the user's allergy), let code place it in every call.

## 3. Do you need retrieval?

| Situation | Use |
|---|---|
| Everything fits comfortably in the context and changes rarely | Put it all in, with prompt caching. Anthropic's guidance (2024) used about 200,000 tokens as the line; check cost and quality for your model |
| Large or changing document collection | Retrieval |
| Answers are numbers, counts, filters ("orders over 500 last month") | A database query through a tool. Vector search cannot count |
| Relations across many documents | Structured extraction first, then query; graph approaches if that fails |
| Questions in several hops, or over code | Let the model search itself with search, find, and read tools. Better on such questions, but more calls and more delay |
| Few documents with complex layout | Give pages as images or PDF to a multimodal model instead of parsing them |
| Style or format | Not retrieval: examples or fine-tuning |

## 4. Building retrieval

1. **Parse.** Look at the extracted text of the ugliest ten files. Tables, columns, scans, headers, and footers break here, and nothing later repairs it.
2. **Chunk** along the structure (headings, clauses, functions). Start around 300 to 800 tokens with the heading path attached. Keep tables whole, with their title. Check the input limit of the embedding model and the reranker: many cut off silently at 512 tokens, the reranker counts question and chunk together, and languages other than English use more tokens per word. Split a longer table by rows and repeat its header.
3. **Give chunks their context.** "It rises to 15% in the second year" is useless alone. Prepend document title, section, date, or a generated sentence that situates the chunk. Anthropic reported in 2024 that contextual embeddings plus contextual BM25 cut top-20 retrieval failures by 49%, and by 67% with reranking, on their datasets. Expect a different number on yours.
4. **Search both ways:** keyword (BM25) catches codes, names, and exact terms; embeddings catch paraphrase. Combine with reciprocal rank fusion.
5. **Rerank** the top 50 to 150 with a cross-encoder and keep the top 5 to 20.
6. **Filter by metadata** (product, version, language, date) and **by permission**, inside both the keyword and the vector query. Test a narrow filter: many vector indexes pick the nearest candidates first and filter afterwards, so a small customer gets few results or none. Look for filtered or iterative search, or partition by customer.
7. **Handle the question:** rewrite follow-ups into standalone questions; split multi-part questions; search in the documents' language.
8. **Generate with citations,** then verify in code that the cited IDs were in the context, and that quoted text appears in the source.

```python
from collections import defaultdict

def reciprocal_rank_fusion(rankings: list[list[str]], k: int = 60) -> list[str]:
    """Merge ranked lists of ids (best first). Uses ranks, so score scales do not matter."""
    score = defaultdict(float)
    for ranking in rankings:
        for rank, doc_id in enumerate(dict.fromkeys(ranking), start=1):   # an id counts once per list
            score[doc_id] += 1.0 / (k + rank)
    return sorted(score, key=score.get, reverse=True)
```

A normal database with a vector extension is enough for most collections. Choose a dedicated vector store for a measured need.

## 5. Measuring retrieval by itself

Build 50 to 100 questions with the passages that answer them. Write questions as users do: short, misspelled, in their words. Questions generated by a model from the chunk reuse its vocabulary and make retrieval look better than it is.

- **Recall@k:** share of questions whose needed passage is in the top k. The ceiling for everything after it.
- **MRR or NDCG:** is it near the top?
- Then generation, given the right passages: correct, supported by the sources, complete?
- Then the unanswerable set: how often does it rightly decline?

| Recall@k | Answer given correct passages | Work on |
|---|---|---|
| Low | Anything | Parsing, chunking, hybrid search, query rewriting |
| High | Low | Prompt, amount and order of context, model |
| High | High, users still unhappy | The eval set does not match real questions |

## 6. Keeping it right

- Reindex when content **or permissions** change, and **delete** what was deleted. Withdrawn policies and withdrawn access rights left in the index are classic incidents. For sensitive documents, check the user's current rights on the retrieved ids again before the model sees them.
- Store source, version, and date with each chunk. Prefer the newest valid version; let the answer mention conflicts.
- Changing the embedding model means re-embedding everything. Record model and version with the index.
- Log question, retrieved IDs, and answer, so any complaint can be replayed.

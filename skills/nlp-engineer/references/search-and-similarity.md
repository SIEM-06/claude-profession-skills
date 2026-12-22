# Search, similarity, and topics

Read this when building search, matching or deduplicating texts, or finding themes. For question answering on top of search, see the `llm-genai-engineer` skill.

## 1. Search in steps

1. **Look at the queries.** The 100 most frequent, 100 random rare ones, and all without results.
2. **Keyword search (BM25)** with an analyser for the language, field weights (title over body), synonyms from real queries, and typo tolerance. This is the baseline; many projects can stop here.
3. **Embeddings** for paraphrase and across languages.
4. **Hybrid:** merge both by rank with reciprocal rank fusion: score = Σ weight ÷ (60 + rank). Tune the weights on labelled queries, or a noisy embedding list pushes an exact part number down.
5. **Rerank** the top 50 to 150 with a cross-encoder.
6. **Business signals:** availability, freshness, popularity. Tune these openly.

Embeddings alone are weak on part numbers, names, new words, and negation. Keyword search alone is weak on "cheap flat near campus" when the text says "affordable apartment close to the university".

## 2. Choosing an embedding model

- Test three on **your** queries. Public ranking lists (such as MTEB) help to shortlist; mind the language column.
- Check maximum length (text beyond it is ignored, silently), required prefixes, dimension, licence, speed.
- Normalise vectors, then the dot product equals cosine similarity.
- **A cosine of 0.8 has no fixed meaning.** Each model has its own scale. Set thresholds from labelled pairs.
- **Long documents:** cut them along headings into pieces that fit, search the pieces, then keep the best piece per document before reranking and measuring.
- **Filters** (customer, language, in stock) belong inside the vector search. Filtering the finished top k returns few results or none when the filter is narrow. Measure recall with the real filters on.
- Exact search is fast enough for some hundred thousand vectors. Approximate indexes lose some hits: measure recall against the exact result.
- Never mix vectors of two models or versions in one index.

## 3. Measuring search

Collect query, document, and relevance (0 to 3) for 50 to 200 queries across frequent, rare, and hard ones. Judge the pooled top results of **all** systems you compare; an unjudged document is unknown, not irrelevant. The function below counts it as 0 and reports the share: if a new system has many, judge them before comparing.

| Metric | Answers |
|---|---|
| Recall@k | Is it among the candidates? |
| MRR | How far down is the first good result? |
| NDCG@k | Is the order good, with graded relevance? |
| Rate without results | Where does search fail visibly? |

```python
import numpy as np

def ndcg_at_k(ranked_ids, relevance: dict, k=10) -> tuple[float, float]:
    """(NDCG, share of the top k that nobody judged). Average queries with np.nanmean."""
    top = list(ranked_ids[:k])
    if len(set(top)) < len(top):
        raise ValueError("the same document twice: merge its chunks first")
    gain = lambda rels: sum((2**r - 1) / np.log2(i + 2) for i, r in enumerate(rels))
    ideal = gain(sorted(relevance.values(), reverse=True)[:k])
    score = gain([relevance.get(d, 0) for d in top]) / ideal if ideal else float("nan")
    return score, sum(d not in relevance for d in top) / max(1, len(top))
```

Clicks are biased by position. Use them for ideas and for online tests, and with care as labels.

**Fine-tuning** a retriever pays when the domain has its own language: pairs of query and good document, with hard negatives (high rank, but wrong). Remove false negatives first, or you train it to miss good results.

## 4. Duplicates and matching

1. Exact after normalising.
2. Near duplicates by shared pieces: MinHash with locality-sensitive hashing.
3. Same meaning: embeddings to find candidates, then a stricter model or person to decide.
4. For records (companies, people): narrow down by a cheap key, compare field by field, decide with rules or a model, keep an uncertain band for review.

Comparing all pairs grows with the square: 100,000 texts make 5 billion pairs. Therefore candidates first. Beware of chains: A resembles B, B resembles C, but A does not resemble C. Never delete automatically; mark and link.

## 5. "What are people talking about?"

1. Read 100 texts and write themes by hand. Often that is already the answer.
2. For volume: embed, reduce dimensions, cluster (such as HDBSCAN), describe each cluster by typical words and by its most central texts.
3. Name clusters by reading 20 members, including distant ones. An LLM may suggest names from samples; a person confirms.
4. Check stability: other seed, half of the data. Themes that vanish are not themes.
5. For repeated reporting, **turn themes into a classifier** with definitions. Clusters change from run to run, so a trend over clusters is not a trend.

Report share **and** number, the period, example quotes without personal data, and how much was not assigned. Who writes is not who is affected: complaints describe those who complain.

## 6. Keywords and summaries

- Extractive (chosen sentences) can be verified; generated summaries read better and can be wrong. For important use check numbers, names, and negation against the source.
- ROUGE measures word overlap, not truth. Judge by criteria: are the main points there, is everything supported, is anything misleading?

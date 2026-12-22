# Image retrieval

Source: `Bai10_ImageRetrieval`.

Search a large image database with a query (keyword, image, click).

## Search methods

1. Metadata (concept-based): depends on annotation quality; manual labeling is expensive.
2. Content-based (CBIR): color, texture, shape, objects. "Similarity" can mean color, texture or semantic category.
3. Collection exploration: summarize, visualize, navigate.

## Binary relevance (slide example: results 1, 3, 5 of top 5 are relevant; 3 relevant in total)

- Precision@k = relevant in top k / k → 1, 0.5, 0.67, 0.5, 0.6.
- Recall@k = relevant in top k / all relevant → 0.33, 0.33, 0.67, 0.67, 1.
- F1@k: harmonic mean.
- MRR: mean of 1/rank of the first relevant result (0 if none). Example (1 + 0.5 + 0.2)/3 = 0.567. Ignores later results.
- AP: mean of Precision@k at relevant positions. (1 + 2/3 + 3/5)/3 = 0.756. Relevant at 1,2,3 gives 1.
- MAP: mean AP over queries.

## Graded relevance (0–5)

CG@k = sum of relevance scores in top k (3,2,3,0,1 → CG@5 = 9). Ignores order. The slides stop at CG; DCG/NDCG are not covered.

## Code

`calc_recall_at_k(T, Y, k)`: fraction of queries whose target label is among the top-k predicted labels. Further reading: Deep Image Retrieval survey (arXiv 2101.11282).

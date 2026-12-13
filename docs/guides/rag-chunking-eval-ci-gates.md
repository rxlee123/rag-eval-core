# Catch a chunking regression that Recall@3 and MRR miss

A returns question needs both the policy and the fee schedule. After a chunking change the policy still ranks first. The fee schedule slips from second to third, behind an FAQ. Both documents still make the top three. Which CI check notices?

## Replay two rankings offline

Save [rank.py](https://gist.github.com/rxlee123/ef1b7b21bccb4a49c3aac871a2c43433) in a clean [RAG Eval Core](https://github.com/rxlee123/rag-eval-core) checkout and run `python3 rank.py` with Python 3.12. It creates `fixed.jsonl` and `overlap.jsonl` and refuses to overwrite them. These are illustrative frozen rankings. No model or judge runs during scoring.

| Strategy | Unique parents for returns | Recall@3 | MRR | nDCG@3 |
| --- | --- | ---: | ---: | ---: |
| Fixed | policy, fees, faq | 1 | 1 | 1.0000 |
| Overlap | policy, faq, fees | 1 | 1 | 0.9599 |

Scores average two queries equally. The shipping query always gets its only relevant document first. Core computes recall (fraction of relevant documents found) and MRR (mean reciprocal rank of the first hit, zero for a miss). The script also computes binary nDCG. A hit at rank `r` earns `1/log2(r+1)`. Divide the sum by the best possible sum at the cutoff. For returns the candidate gets `(1 + 0.5)/(1 + 0.63093) ≈ 0.9197`. Averaging with shipping gives 0.9599.

## Agree on what occupies a rank

Core drops repeated IDs before cutting to k. The [Action](https://github.com/rxlee123/rag-eval-action) lets repeats consume ranks and looks through the supplied list for MRR. For a pipeline that serves unique documents, map chunks to stable parent IDs and use `rank_ids(ids, 3)` once before both scorers. This bounds MRR to three too. If your actual prompt holds three raw chunks, measure evidence coverage in those slots separately. Collapsing parents can hide wasted context.

## Gate the candidate

Check the reviewed script into the checkout. After checkout and Python 3.12 setup, add these steps on Ubuntu.

```yaml
- run: python rank.py
- uses: rxlee123/rag-eval-action@v1
  with:
    eval-file: overlap.jsonl
    top-k: '3'
    min-recall-at-k: '0.95'
    min-mrr: '0.95'
    min-ndcg-at-k: '0.98'
```

Only the nDCG floor fails. Switch to `fixed.jsonl` for a passing control. For real builds, replace `fixtures` with fresh rankings from each index. Freeze the corpus, query labels, embedding revision, retrieval depth and tie breaker. Keep empty results as `[]` so misses count. Review per-query changes in `rag-eval-report.json` and calibrate floors on a representative baseline. The Action checks absolute floors. It cannot infer a baseline from the other file.

**Disclosure.** We maintain this free MIT project and sell the [$19 RAG & Chunking Eval Pro Kit](https://rxlee3.gumroad.com/l/svysul) and the [$39 Complete 5-in-1 Suite Bundle](https://rxlee3.gumroad.com/l/qklfjg). The example requires no purchase. [Compare editions](https://rxlee123.github.io/). Written with AI assistance.

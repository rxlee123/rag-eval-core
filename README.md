# rag-eval-core

Measure Recall@k and MRR@k on recorded search results. Runs locally on Python 3.10+ with zero runtime dependencies.

> **GitHub Action (CI)** · `uses: rxlee123/rag-eval-action@v1`<br>
> [Copy the workflow for ranked results](https://github.com/rxlee123/rag-eval-action) · [RAG Eval Pro Kit · $19](https://rxlee3.gumroad.com/l/svysul)

```sh
python -m pip install .
rag-eval-core examples/gold.jsonl examples/recorded.jsonl -k 5
```

Or run `python -m rag_eval_core.cli examples/gold.jsonl examples/recorded.jsonl` directly from this checkout. The ten synthetic queries include two misses. Expect recall 0.8.

## Score your own retriever

Write one JSON object per line in each file. Use the same query IDs in both files. A gold row lists distinct relevant document IDs.

```json
{"id":"q1","relevant":["doc-a","doc-b"]}
```

A result row lists document IDs in descending rank. Objects with an `id` field work too. Use an empty array for a miss.

```json
{"id":"q1","results":["other","doc-a","doc-a","doc-b"]}
```

At k=2 this query has recall 0.5 and reciprocal rank 0.5. At k=3 recall reaches 1 because repeated IDs collapse before the cutoff. Recall divides hits by the number of relevant documents. Reciprocal rank is 1 divided by the first hit's rank or zero for a miss. Both metrics are averaged across queries. Invalid or incomplete inputs exit 2.

| Included | Free Core | Pro Kit · $19 USD |
|---|---|---|
| MIT source, JSONL replay, Recall and MRR | Yes | Yes |
| Synthetic queries | 10 | 40 plus 30 documents |
| BM25, TF-IDF and three local chunkers | — | Yes |
| Hit rate, precision, nDCG, evidence and budget checks | — | Yes |
| A/B gate, HTML, JUnit and PR Markdown | — | Yes |
| Dockerfile, Actions workflow and evaluation playbook | — | Yes |

[Get the RAG & Chunking Eval Pro Kit](https://rxlee3.gumroad.com/l/svysul) for a one-time purchase. Core is independently usable under MIT. Both editions were created with AI assistance by RannyX.

For development run `python -m pip install pytest` and `python -m pytest -q`.

## Engineering Guide

[Catch a chunking regression that Recall@3 and MRR miss](docs/guides/rag-chunking-eval-ci-gates.md) · [Run the example](https://gist.github.com/rxlee123/ef1b7b21bccb4a49c3aac871a2c43433)

## Related tools

Other MIT cores:

- [agent-eval-core](https://github.com/rxlee123/agent-eval-core)
- [llm-cost-core](https://github.com/rxlee123/llm-cost-core)
- [mcp-guard-core](https://github.com/rxlee123/mcp-guard-core)
- [mcp-server-starter-core](https://github.com/rxlee123/mcp-server-starter-core)

[Compare all five kits](https://rxlee123.github.io/) or [buy the Complete 5-in-1 Suite Bundle for $39](https://rxlee3.gumroad.com/l/qklfjg).

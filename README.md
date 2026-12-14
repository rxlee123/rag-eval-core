# rag-eval-core

[![CI](https://github.com/rxlee123/rag-eval-core/actions/workflows/ci.yml/badge.svg?branch=main)](https://github.com/rxlee123/rag-eval-core/actions/workflows/ci.yml)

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

## Try it without installing anything

Try the same checks in your browser with the free [RAG Recall@k, MRR & nDCG@k Evaluator](https://rxlee123.github.io/tools/rag-eval-sandbox.html) page — no install, no upload, no account. It loads a local fixture you can edit and copies a ready-to-paste CI gate when you are done.

Before you reindex, use the free [RAG Chunking Visualizer](https://rxlee123.github.io/tools/rag-chunk-visualizer.html) to compare how four chunking strategies split the same document.

For a local report on duplicate chunks and Markdown fence splits, run [`rag_chunk_audit.py`](https://gist.github.com/rxlee123/2aab5d272cfcfad0874947cb269df134) with `notes.md --json`.

Estimate index size and monthly embedding costs with [`rag_vector_cost_calc.py`](https://gist.github.com/rxlee123/7abc44ce4a52ed87ae1f016e9a4d05f7).

Compare scenarios in your browser with the [RAG Embedding & Index Cost Calculator](https://rxlee123.github.io/tools/rag-embedding-index-cost-calculator.html).

## Run it as an MCP server

The packaged stdio server [`rag-eval-mcp-server`](https://github.com/rxlee123/rag-eval-mcp-server) is published in the [Official MCP Registry](https://registry.modelcontextprotocol.io/) as `io.github.rxlee123/rag-eval-mcp-server` and to GitHub Container Registry, so any MCP client can start it with:

```sh
docker run -i --rm ghcr.io/rxlee123/rag-eval-mcp-server:1.0.3
```

Point Claude Desktop, Cursor or another MCP client at that command, or copy the `mcpServers` snippet from the [servers section](https://rxlee123.github.io/#servers) of the storefront. Free tool coverage is the same as this core; the Pro kit adds the reporting layer.

## Related tools

Other MIT cores:

- [agent-eval-core](https://github.com/rxlee123/agent-eval-core)
- [llm-cost-core](https://github.com/rxlee123/llm-cost-core)
- [mcp-guard-core](https://github.com/rxlee123/mcp-guard-core)
- [mcp-server-starter-core](https://github.com/rxlee123/mcp-server-starter-core)

[Compare all five kits](https://rxlee123.github.io/) or [buy the Complete 5-in-1 Suite Bundle for $39](https://rxlee3.gumroad.com/l/qklfjg).

The [7-in-1 All-Access Suite ($49)](https://rxlee3.gumroad.com/l/memccg) saves $80 compared with buying all seven kits separately.

[Free browser tool](https://rxlee123.github.io/tools/rag-eval-sandbox.html) · [All free tools](https://rxlee123.github.io/tools/) · [Fixed-scope RannyX Engineering Studio services](https://rxlee123.github.io/#services)

Tool #20: [LLM Context-Window Packer](https://rxlee123.github.io/tools/llm-context-window-packer.html) — fit prompts, RAG context, and tool output to a model budget.

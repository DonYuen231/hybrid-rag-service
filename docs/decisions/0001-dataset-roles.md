# 0001: Dataset roles

Status: approved by Don, Dec 6, 2026

## Context

The first plan used FiQA only. FiQA is a good retrieval benchmark, but it is short forum answers with no metadata, no gold answers, and single-hop questions. That means chunking, metadata filters, query rewriting, abstention, and answer quality could not be shown or measured on it. Published results also show hybrid search barely beats dense search on FiQA, so the demo would have little to show.

## Decision

- **MultiHop-RAG** (yixuantt/MultiHopRAG, ODC-By) is the main demo and main eval set. 609 long news articles with metadata, and 2,556 questions with gold answers and evidence, including 301 with no answer in the corpus.
- **BEIR FiQA** (BeIR/fiqa) is the scale benchmark. 57,638 documents and 648 labeled test queries. Used for the HNSW index study, latency, cache load, and the CI mini-corpus.
- **FinanceBench** open sample (PatronusAI/financebench, CC BY-NC 4.0) is the version 2 long-document set. 150 questions over SEC filings with gold pages.

## Consequences

- MultiHop-RAG has no official split. We make a seeded, stratified 30% dev and 70% test split and run test once per reported result.
- Evidence must be mapped to articles and chunks to get retrieval labels. That mapping is its own decision record.
- The project loads two corpora in version 1, so the loaders and schema must handle more than one dataset.
- FinanceBench is non-commercial. Fine for a portfolio, and the README says so.

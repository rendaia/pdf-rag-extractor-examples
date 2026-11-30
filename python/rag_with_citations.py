"""Answer a question from a public PDF and cite the page — no vector database or LLM key needed.

Chunks come from the Actor with their original page numbers; a tiny BM25 ranker picks the best ones.
Swap the ranker for your embedding model and vector store in production.

APIFY_TOKEN=... python rag_with_citations.py "When is the failure-to-file penalty charged?"
"""

import math
import os
import re
import sys
from collections import Counter

from apify_client import ApifyClient

ACTOR = "rendaia/pdf-markdown-tables-rag-extractor"
PDF = "https://www.irs.gov/pub/irs-pdf/p15.pdf"
question = sys.argv[1] if len(sys.argv) > 1 else "What is the maximum failure-to-file penalty?"

client = ApifyClient(os.environ["APIFY_TOKEN"])
run = client.actor(ACTOR).call(logger=None, run_input={
    "urls": [PDF], "pageRange": "36-40", "enableChunking": True, "chunkSizeTokens": 200, "chunkOverlapTokens": 20,
})
chunks = [c | {"source": row["url"]} for row in client.dataset(run["defaultDatasetId"]).iterate_items()
          if row["status"] == "ok" for c in row["chunks"]]

tokenize = lambda text: re.findall(r"[a-z0-9]+", text.lower())
docs = [tokenize(c["content"]) for c in chunks]
avg = sum(map(len, docs)) / len(docs)
df = Counter(term for doc in docs for term in set(doc))


def bm25(query, doc, k1=1.5, b=0.75):
    tf = Counter(doc)
    return sum(math.log(1 + (len(docs) - df[t] + 0.5) / (df[t] + 0.5)) * tf[t] * (k1 + 1)
               / (tf[t] + k1 * (1 - b + b * len(doc) / avg)) for t in tokenize(query) if t in tf)


best = sorted(range(len(chunks)), key=lambda i: bm25(question, docs[i]), reverse=True)[:3]
print(f"Q: {question}\n")
for i in best:
    c = chunks[i]
    print(f"[{c['source']} — page {c['pageStart']}] {c['content'][:350].strip()}…\n")

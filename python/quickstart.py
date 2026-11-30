"""Extract Markdown, tables and page-cited chunks from a public PDF.

pip install apify-client
APIFY_TOKEN=... python quickstart.py [PDF_URL] [PAGE_RANGE]
"""

import json
import os
import sys

from apify_client import ApifyClient

ACTOR = "rendaia/pdf-markdown-tables-rag-extractor"
url = sys.argv[1] if len(sys.argv) > 1 else "https://www.irs.gov/pub/irs-pdf/p15.pdf"
page_range = sys.argv[2] if len(sys.argv) > 2 else "39"

client = ApifyClient(os.environ["APIFY_TOKEN"])
run = client.actor(ACTOR).call(logger=None, run_input={
    "urls": [url], "pageRange": page_range, "outputFormat": "markdown",
    "enableChunking": True, "chunkSizeTokens": 300, "chunkOverlapTokens": 30,
})
for row in client.dataset(run["defaultDatasetId"]).iterate_items():
    if row["status"] != "ok":
        print(row["url"], row["status"], row.get("error"))
        continue
    print(f"{row['url']} — {row['pageCount']} pages, processed {row['processedPages']}")
    for table in row["tables"]:
        print(f"\nTable on page {table['page']}:\n{table['markdownTable']}")
    first = row["chunks"][0]
    print(f"\n{len(row['chunks'])} chunks; first one (page {first['pageStart']}, ~{first['estimatedTokens']} tokens):")
    print(first["content"][:400])
    print("\nRun charges:", json.dumps(client.run(run["id"]).get().get("chargedEventCounts")))

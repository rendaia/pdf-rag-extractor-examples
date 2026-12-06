# EvidentPage PDF — PDF extraction with source-page citations

![EvidentPage PDF](https://rendaia.github.io/identidade/evidentpage-pdf-social.png)

Build an n8n or Python workflow that can point someone to the source page of a retrieved passage. Run **[EvidentPage PDF on Apify](https://apify.com/rendaia/pdf-markdown-tables-rag-extractor?utm_source=github&utm_medium=readme&utm_campaign=examples)** with public URLs for text-based PDFs and get back:

- clean **Markdown**;
- **tables** as JSON with their page number;
- **chunks** tagged with their source page, ready for RAG.

Start with the [actual page-citation output](outputs/python-rag-with-citations.txt), then [import the n8n workflow](n8n/) or [run the Python example](python/rag_with_citations.py). The n8n examples emit one item per chunk with `text`, `source` and `page`. Keep those fields together when you index the chunk so the reader can verify the source.

Use it for digital reports and documents when the original page matters. If your input is an image-only scan, choose an OCR workflow first. For borderless tables, verify the output or choose an extractor designed for that layout.

This repository contains client examples only. The Actor runs on Apify.

| Example | What it shows | Real output |
| --- | --- | --- |
| [`python/quickstart.py`](python/quickstart.py) | Markdown, tables and chunks from one page of a public report | [outputs/python-quickstart.txt](outputs/python-quickstart.txt) |
| [`python/rag_with_citations.py`](python/rag_with_citations.py) | Answer a question with a page citation (BM25, no vector DB, no LLM key) | [outputs/python-rag-with-citations.txt](outputs/python-rag-with-citations.txt) |
| [`python/documentos_oficiais_br.py`](python/documentos_oficiais_br.py) | Brazilian official gazette (Diário Oficial) to Markdown and tables, in Portuguese | [outputs/python-documentos-oficiais-br.txt](outputs/python-documentos-oficiais-br.txt) |
| [`javascript/quickstart.mjs`](javascript/quickstart.mjs) | Same as the Python quickstart, with the Node.js client | [outputs/javascript-quickstart.txt](outputs/javascript-quickstart.txt) |
| [`mcp/`](mcp/) | Use it as a tool in Claude, Cursor or any MCP client; includes a raw JSON-RPC client | [outputs/mcp-call.txt](outputs/mcp-call.txt) |
| [`n8n/`](n8n/) | n8n workflows: extract a PDF, then split chunks into items for a vector store | see the folder |

Every output file was captured from a real run on 27/11/2026.

## Setup

1. Create a free Apify account (no card required) and copy your API token from Console → Settings → API & Integrations.
2. Set the token in your shell:
   - Linux/macOS: `export APIFY_TOKEN=...`
   - PowerShell: `$env:APIFY_TOKEN="..."`
3. Install the client and run an example:
   - Python: `pip install apify-client`, then `python python/quickstart.py`.
   - Node.js 20 or newer: `cd javascript && npm install && node quickstart.mjs`.

## Pricing (pay per event)

| Event | Price |
| --- | --- |
| Successfully extracted document | US$ 0.0015 |
| Page of a successful document | US$ 0.0002 |

- Errors, encrypted files and scanned (image-only) documents are **not charged**.
- A 10-page PDF costs US$ 0.0035.
- Set a maximum cost per run to cap spending.

## Limits

- Born-digital PDFs only; there is no OCR.
- Up to 100 pages per run. Use `pageRange` for longer files.
- Tables are detected only when drawn with ruling lines.

Full details are on the [Actor page](https://apify.com/rendaia/pdf-markdown-tables-rag-extractor?utm_source=github&utm_medium=readme&utm_campaign=examples).

## License

The example code is released under the MIT License (see `LICENSE`). The Actor itself is a commercial service on Apify.

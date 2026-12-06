# n8n Creator Dashboard: text for the two submissions

## Template 1: `pdf-to-rag-chunks-apify-node.json`

**Title:** Extract page-cited RAG chunks and tables from PDF URLs with Apify

**Description:**

Turn any public PDF URL into chunks ready for a vector store. Each chunk carries the **page number it came from**, so your AI agent can cite its sources. Ruled tables come back as JSON too.

How it works:

1. **PDF to process** sets the PDF URL and an optional page range, for example `39` or `1-20`.
2. **Extract PDF (Apify)** runs the *EvidentPage PDF* Actor with the official Apify node and returns Markdown, tables and chunks.
3. **Only successful documents** drops failed or scanned files. Those are never charged.
4. **One item per chunk** and **Chunk for vector store** output `{ text, source, page, tokens }`.

Connect the last node to Pinecone, Qdrant, Supabase Vector Store, or an embeddings node.

Setup:

- Install the Apify community node (`@apify/n8n-nodes-apify`).
- Add an **Apify API** credential with your token. A free Apify account works.

Cost:

- US$ 0.0015 per successful document plus US$ 0.0002 per page.
- The node sets a US$ 0.05 maximum charge per run.

**Categories:** AI, Document Ops, Data & Storage

## Template 2: `pdf-to-rag-chunks-http.json`

**Title:** PDF URL to page-cited RAG chunks with the HTTP Request node (no community node)

**Description:** The same pipeline as above, using only built-in nodes. The HTTP Request node calls the Apify `run-sync-get-dataset-items` endpoint.

Create a **Header Auth** credential:

- **Name:** `Authorization`
- **Value:** `Bearer <your Apify token>`

The output is one item per chunk with `text`, `source` (the PDF URL) and `page`. Use it for RAG ingestion or document Q&A.

**Categories:** AI, Document Ops

**Tested:** both workflows were run end to end on 27/11/2026 (self-hosted n8n 1.123, Apify node 0.7.0). Each returned 7 chunks from page 39 of IRS Publication 15.

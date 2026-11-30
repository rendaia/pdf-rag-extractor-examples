# n8n workflows: PDF URL to page-cited RAG chunks

Two equivalent workflows. Both extract a public PDF with the Apify Actor, keep successful documents, and output **one item per chunk** with `text`, `source`, `page` and `tokens`, ready for a vector store node (Pinecone, Qdrant, Supabase and others) or an AI Agent.

| File | Uses | Credential |
| --- | --- | --- |
| [`pdf-to-rag-chunks-apify-node.json`](pdf-to-rag-chunks-apify-node.json) | Official Apify node (`@apify/n8n-nodes-apify`), operation *Run actor and get dataset* | **Apify API** (your API token) |
| [`pdf-to-rag-chunks-http.json`](pdf-to-rag-chunks-http.json) | Built-in **HTTP Request** node calling `run-sync-get-dataset-items`; no community node needed | **Header Auth**: name `Authorization`, value `Bearer <your token>` |

**Tested** on 27/11/2026 with self-hosted n8n 1.123 and Apify node 0.7.0. Each workflow returned 1 successful document and 7 chunks from page 39 of IRS Publication 15. See [`../outputs/n8n-apify-node.txt`](../outputs/n8n-apify-node.txt) and [`../outputs/n8n-http-request.txt`](../outputs/n8n-http-request.txt).

## Use

1. In n8n, go to **Workflows → Import from File** and choose one JSON file.
2. Create the credential shown above and select it in the **Extract PDF (Apify)** node.
3. Change `pdfUrl` and `pageRange` in **PDF to process** (blank `pageRange` = all pages, up to 100 per run).
4. Run the workflow. Connect **Chunk for vector store** to your vector store or embeddings node.

The Apify-node version sets 2,048 MB of memory and a US$ 0.05 maximum charge per run. Adjust these in the node.

## Cost

US$ 0.0015 per successful document plus US$ 0.0002 per page. The example (1 page) costs US$ 0.0017. Errors and scanned documents are free.

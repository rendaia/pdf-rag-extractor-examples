# Use the PDF extractor from MCP clients

The Apify MCP server exposes the Actor as a tool. Add `get-dataset-items` so the assistant can read the Markdown, tables and chunks after the run.

**Server URL:** `https://mcp.apify.com/?tools=rendaia/pdf-markdown-tables-rag-extractor,get-dataset-items`

## Claude Desktop, Cursor and other clients with remote MCP + OAuth

```json
{
  "mcpServers": {
    "pdf-extractor": {
      "url": "https://mcp.apify.com/?tools=rendaia/pdf-markdown-tables-rag-extractor,get-dataset-items"
    }
  }
}
```

The client opens a browser to sign in to Apify the first time.

## Clients that need a token header

```json
{
  "mcpServers": {
    "pdf-extractor": {
      "url": "https://mcp.apify.com/?tools=rendaia/pdf-markdown-tables-rag-extractor,get-dataset-items",
      "headers": { "Authorization": "Bearer ${APIFY_TOKEN}" }
    }
  }
}
```

## Try it without a client

`APIFY_TOKEN=... python mcp_call.py` runs the protocol by hand: `initialize`, `tools/list`, `tools/call`, then `get-dataset-items`. See [`../outputs/mcp-call.txt`](../outputs/mcp-call.txt) for a real run.

**Prompt idea:** "Extract the tables from page 39 of https://www.irs.gov/pub/irs-pdf/p15.pdf and summarize the 2025 social security wage base."

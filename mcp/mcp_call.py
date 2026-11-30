"""Call the Actor through the hosted Apify MCP server with plain JSON-RPC (no MCP SDK needed).

APIFY_TOKEN=... python mcp_call.py [PDF_URL]
1) initialize  2) tools/list  3) tools/call on the Actor  4) get-dataset-items for the Markdown.
"""

import json
import os
import sys
import urllib.request

ACTOR = "rendaia/pdf-markdown-tables-rag-extractor"
URL = f"https://mcp.apify.com/?tools={ACTOR},get-dataset-items"
PDF = sys.argv[1] if len(sys.argv) > 1 else "https://www.w3.org/WAI/ER/tests/xhtml/testfiles/resources/pdf/dummy.pdf"
session = None


def rpc(method, params=None, id_=1):
    global session
    headers = {"Authorization": f"Bearer {os.environ['APIFY_TOKEN']}", "Content-Type": "application/json",
               "Accept": "application/json, text/event-stream"}
    if session:
        headers["Mcp-Session-Id"] = session
    body = {"jsonrpc": "2.0", "method": method} | ({"id": id_} if id_ else {}) | ({"params": params} if params else {})
    with urllib.request.urlopen(urllib.request.Request(URL, json.dumps(body).encode(), headers), timeout=300) as r:
        session = r.headers.get("Mcp-Session-Id", session)
        text = r.read().decode("utf-8")
    data = [line[5:] for line in text.splitlines() if line.startswith("data:")] or [text]
    return json.loads(data[-1]) if data[-1].strip() else None


def first_json(result):
    """Tool results can hold several text blocks; the first one starts with the JSON payload."""
    text = next(c["text"] for c in result["result"]["content"] if c.get("type") == "text")
    return json.JSONDecoder().raw_decode(text.lstrip())[0]


rpc("initialize", {"protocolVersion": "2025-06-18", "capabilities": {}, "clientInfo": {"name": "example", "version": "1"}})
rpc("notifications/initialized", id_=None)
tools = [t["name"] for t in rpc("tools/list", id_=2)["result"]["tools"]]
print("Tools:", tools)
actor_tool = next(t for t in tools if t.endswith("pdf-markdown-tables-rag-extractor"))
run = first_json(rpc("tools/call", {"name": actor_tool, "arguments": {"urls": [PDF]}}, id_=3))
print("Run:", run["status"], "dataset:", run["storages"]["datasets"]["default"]["id"])
items = first_json(rpc("tools/call", {"name": "get-dataset-items",
                                               "arguments": {"datasetId": run["storages"]["datasets"]["default"]["id"]}}, id_=4))
for row in items["items"]:
    print(row["status"], row["url"], "\n" + row.get("markdown", "")[:300])

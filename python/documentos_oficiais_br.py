"""Extrai texto e tabelas de um ato oficial brasileiro (Diário Oficial) com citação de página.

APIFY_TOKEN=... python documentos_oficiais_br.py [URL_DO_PDF]
Atos oficiais não são protegidos por direito autoral (Lei 9.610/98, art. 8º, IV).
"""

import os
import sys

from apify_client import ApifyClient

URL = sys.argv[1] if len(sys.argv) > 1 else (
    "https://www2.camara.leg.br/legin/fed/medpro/2026/medidaprovisoria-1368-18-junho-2026-799372-anexo-pe.pdf")

client = ApifyClient(os.environ["APIFY_TOKEN"])
run = client.actor("rendaia/pdf-markdown-tables-rag-extractor").call(logger=None, run_input={
    "urls": [URL], "outputFormat": "markdown", "enableChunking": True, "chunkSizeTokens": 250, "chunkOverlapTokens": 25,
})
for linha in client.dataset(run["defaultDatasetId"]).iterate_items():
    print(f"Status: {linha['status']} | páginas: {linha.get('pageCount')} | tabelas: {len(linha.get('tables', []))}")
    if linha["status"] == "ok":
        print(linha["markdown"][:1200])
        print(f"\n{len(linha['chunks'])} trechos para RAG; o primeiro cita a página {linha['chunks'][0]['pageStart']}.")

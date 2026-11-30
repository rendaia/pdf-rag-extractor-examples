// npm install apify-client
// APIFY_TOKEN=... node quickstart.mjs [PDF_URL] [PAGE_RANGE]
import { ApifyClient } from 'apify-client';

const [url = 'https://www.irs.gov/pub/irs-pdf/p15.pdf', pageRange = '39'] = process.argv.slice(2);
const client = new ApifyClient({ token: process.env.APIFY_TOKEN });
const run = await client.actor('rendaia/pdf-markdown-tables-rag-extractor').call({
  urls: [url], pageRange, outputFormat: 'markdown', enableChunking: true, chunkSizeTokens: 300, chunkOverlapTokens: 30,
}, { log: null });
const { items } = await client.dataset(run.defaultDatasetId).listItems();
for (const row of items) {
  if (row.status !== 'ok') { console.log(row.url, row.status, row.error); continue; }
  console.log(`${row.url}: ${row.pageCount} pages, processed ${row.processedPages.join(', ')}`);
  for (const table of row.tables) console.log(`\nTable on page ${table.page}:\n${table.markdownTable}`);
  console.log(`\n${row.chunks.length} chunks; first from page ${row.chunks[0].pageStart}:`);
  console.log(row.chunks[0].content.slice(0, 300));
}

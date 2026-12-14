# FDA 510(k) Medical Devices & Drug/Device Recalls API

Fast, zero-proxy **OpenFDA 510(k) clearance & FDA Recall Enforcement scraper** covering all 4 official FDA endpoints (`510k` medical device clearances + `device_recalls`, `drug_recalls`, `food_recalls`) in one unified schema at **`$4 / 1,000` records**.

Try a free live browser lookup (no signup) at **[vimplement-tools.pages.dev/fda-device-lookup/](https://vimplement-tools.pages.dev/fda-device-lookup/)**, then automate daily compliance, MedTech BD & legal monitoring here.

## What This Actor Extracts

- **4 Official OpenFDA Streams in One Run:** Combine `510k` medical device clearances (`176,900+` records) with live `device_recalls`, `drug_recalls`, and `food_recalls` (`88,600+` enforcement reports) with zero API key and zero proxies.
- **510(k) Regulatory Contacts:** Extracts applicant company name, direct FDA regulatory contact name, K-number, specialty (`Orthopedic`, `Cardiovascular`, `Radiology`, etc.), device class, clearance type, decision date, and official `accessdata.fda.gov` summary link.
- **Recall Severity & Class I Alerts:** Filter by `classification` (`Class I`, `Class II`, `Class III`), `status` (`Ongoing`, `Completed`, `Terminated`), `query`, and `state`, extracting recall reason, affected quantity, distribution pattern, and IRES link.
- **Delta Monitoring (`onlyNew: true`):** Persists seen K-numbers and Recall numbers in a named Apify Key-Value Store (`openfda-seen`) so daily scheduled runs only emit and charge for newly published clearances and recalls.

## Transparent Pay-Per-Event Pricing

- **Actor start:** `$0.001`
- **Per extracted FDA record (`record-extracted`):** `$0.004` (`$4` per `1,000` records — already-seen `onlyNew` items are free).

## Example Input

```json
{
  "datasets": ["510k", "device_recalls"],
  "query": "cardiac",
  "onlyNew": false,
  "maxResultsPerDataset": 15
}
```

## Use with MCP (Claude Desktop, Cursor, Windsurf) & n8n

```text
https://mcp.apify.com/?actors=vimplement/openfda-medical-devices-recalls-api
```

Grab **[15 Free n8n Workflows](https://github.com/bergvictor/vimplement-mcp-toolkit)** & Claude/Cursor MCP configs for all **[16+ Zero-Proxy Apify APIs](https://apify.com/vimplement)**, or try all **[14 Free Live Browser Tools](https://vimplement-tools.pages.dev)**.

---

### More Fast Zero-Proxy Actors by Victor (`vimplement`)
- **[ClinicalTrials.gov Studies & PI Contacts API](https://apify.com/vimplement/clinicaltrials-gov-studies-contacts-api)** (`$4/1k`) — Recruiting trials, biotech sponsors & direct emails
- **[SEC Form D Startup Funding Leads](https://apify.com/vimplement/sec-form-d-startup-funding-leads-api)** (`$8/1k`) — Private USD funding rounds, CEOs & phones
- **[SAM.gov US Federal Contracts API](https://apify.com/vimplement/sam-gov-federal-contracts-api)** (`$5/1k`) — Active RFPs & direct `.gov`/`.mil` officer emails
- **[Kalshi & Polymarket Odds API](https://apify.com/vimplement/kalshi-polymarket-prediction-markets-api)** (`$4/1k`) — Live YES/NO %, spreads & 24h volume
- **[PDF & Document to Markdown](https://apify.com/vimplement/document-to-markdown)** (`$4/1k`) — OCR, tables & RAG chunks

> **Need a custom Slack/HubSpot/Clay daily alert pipeline?** Book a $299 flat 48h setup: https://www.vimplement.com/en/book?need=weekly-workflow&service=aiAutomation

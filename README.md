# FDA 510(k) Medical Devices & Drug/Device Recalls API

[![Watch 45s Live Demo on YouTube](https://img.youtube.com/vi/zCCJtfLNIaQ/maxresdefault.jpg)](https://youtu.be/zCCJtfLNIaQ)
> **Watch the live walkthrough:** [OpenFDA 510(k) Medical Devices & Class I-III Recalls API ($4/1k | n8n + MCP Demo)](https://youtu.be/zCCJtfLNIaQ)

Fast, zero-proxy **OpenFDA 510(k) clearance & FDA Recall Enforcement scraper** covering all 4 official FDA endpoints (`510k` medical device clearances + `device_recalls`, `drug_recalls`, `food_recalls`) in one unified schema at **`$4 / 1,000` records** (`$0.004/record`, `$0/mo` minimum).

> **Try free & compare before you automate:**
> - **Free Live Browser Checker (zero signup):** [Free FDA 510(k) & Recalls Lookup](https://vimplement-tools.pages.dev/fda-device-lookup/)
> - **BOFU Comparison & Guide:** [Pharma, Biotech & FDA API Suite (510(k) + Drug Shortages + ClinicalTrials)](https://vimplement-tools.pages.dev/pharma-biotech-fda-api/) · [Claude Code MCP Data APIs Guide](https://vimplement-tools.pages.dev/guides/claude-code-mcp-data-apis/)
> - **Ecosystem & Setup:** [22 Free Tools](https://vimplement-tools.pages.dev) · [22 MIT n8n Workflows](https://vimplement-tools.pages.dev/n8n-templates/) · [22 Live APIs](https://apify.com/vimplement) · [Done-For-You 48h Pipeline Setup (`$299` flat)](https://vimplement-tools.pages.dev/dfy-setup/)

## Why Use This API vs `$500–$2,000/mo` MedTech RA/QA & Recall Databases

| Feature | This Actor (`vimplement`) | MedTech RA/QA & Recall Databases | DIY OpenFDA Scripts |
| --- | --- | --- | --- |
| **Pricing** | **`$4 / 1,000` records** (`$0.004/rec`, `$0/mo`) | `$500–$2,000/mo` seat or annual license | Engineering & hosting time |
| **Data Sources** | **All 4 official OpenFDA streams in one run** | Separate clearance & recall modules | 4 endpoints with differing schemas |
| **Proxies / API Keys** | **None required** | Enterprise login / gated API tier | Query syntax, paging & 404 handling |
| **Contacts & Severity** | **510(k) regulatory contacts + Class I/II/III filters** | Web portal / manual CSV exports | Custom field normalization |
| **Delta Deduplication (`onlyNew`)** | **Built-in KV store (`openfda-seen`, dupes free)** | Email digests only | DIY state database |
| **MCP + n8n Native** | **Yes** (Official MCP Registry + MIT n8n workflows) | No native MCP | Custom HTTP glue |

## 10-Second Claude Code / Cursor MCP Setup

Add this to Claude Desktop, Claude Code, Cursor, VS Code, or Windsurf (or generate multi-Actor configs at **[vimplement-tools.pages.dev/mcp-server/](https://vimplement-tools.pages.dev/mcp-server/)**):

```json
{
  "mcpServers": {
    "openfda-devices-recalls": {
      "type": "http",
      "url": "https://mcp.apify.com/?actors=vimplement/openfda-medical-devices-recalls-api",
      "headers": {
        "Authorization": "Bearer YOUR_APIFY_TOKEN"
      }
    }
  }
}
```

- **n8n Synchronous Endpoint:** `POST https://api.apify.com/v2/acts/vimplement~openfda-medical-devices-recalls-api/run-sync-get-dataset-items`
- **Done-For-You 48h MedTech Pipeline (`$299` flat):** [Get daily 510(k) & Class I recall alerts wired into Slack, HubSpot, Teams, or n8n](https://vimplement-tools.pages.dev/dfy-setup/) — `$0` retainer.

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

## Official Global MCP Registry & Interactive Setup Hubs

Connect this Actor alongside all **22 Live APIs** in seconds:

- **Official Global MCP Registry (`v1.22.0`):** [`io.github.bergvictor/vimplement-mcp-toolkit`](https://registry.modelcontextprotocol.io/v0/servers?search=vimplement) — live listing in the official Model Context Protocol Registry.
- **Interactive MCP Config Generator:** [vimplement-tools.pages.dev/mcp-server/](https://vimplement-tools.pages.dev/mcp-server/) — 1-click copy configs for Claude Desktop, Claude Code, Cursor, VS Code, Windsurf, and n8n.
- **22 Free MIT n8n Workflows:** [vimplement-tools.pages.dev/n8n-templates/](https://vimplement-tools.pages.dev/n8n-templates/) — 1-click copy or download ready-to-import JSON templates (also on [GitHub](https://github.com/bergvictor/vimplement-mcp-toolkit)).
- **22 Free Live Browser Tools:** [vimplement-tools.pages.dev](https://vimplement-tools.pages.dev) — zero-signup live checkers including our [FDA 510(k) & Recalls Lookup](https://vimplement-tools.pages.dev/fda-device-lookup/).
- **Done-For-You 48h Pipeline Setup (`$299` flat):** [Book a custom MedTech / FDA / Slack / HubSpot / n8n setup](https://vimplement-tools.pages.dev/dfy-setup/) — live in 48 hours, fixed price, no retainers.

---

### More Fast Zero-Proxy APIs by Victor (`vimplement` — 22 Live APIs)
- **[OpenFDA Drug Shortages & NDC Approvals API](https://apify.com/vimplement/openfda-drug-shortages-ndc-approvals-api)** (`$5/1k`) — Live FDA drug shortages & Drugs@FDA approvals
- **[ClinicalTrials.gov Studies & PI Contacts API](https://apify.com/vimplement/clinicaltrials-gov-studies-contacts-api)** (`$4/1k`) — Recruiting trials, biotech sponsors & direct emails
- **[US Federal Register Rules & Executive Orders API](https://apify.com/vimplement/federal-register-rules-executive-orders-api)** (`$5/1k`) — FDA/federal final rules & comment deadlines
- **[SEC Form D Startup Funding Leads](https://apify.com/vimplement/sec-form-d-startup-funding-leads-api)** (`$8/1k`) — Private USD funding rounds, CEOs & phones
- **[SAM.gov US Federal Contracts API](https://apify.com/vimplement/sam-gov-federal-contracts-api)** (`$5/1k`) — Active RFPs & direct `.gov`/`.mil` officer emails
- **[PDF & Document to Markdown](https://apify.com/vimplement/document-to-markdown)** (`$4/1k`) — OCR, tables & RAG chunks
- **[Browse all 22 Zero-Proxy Apify APIs](https://apify.com/vimplement)** — Healthcare/FDA, SEC EDGAR, GovCon, jobs, docs, lead gen & AI search

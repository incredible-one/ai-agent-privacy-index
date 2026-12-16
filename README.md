# 2027 AI Agent Privacy, Security & Subprocessor Index (Dec 2026 Snapshot)

An open, primary-source dataset auditing **50 active AI agents, assistants, and workflow automation platforms** across **533 live official vendor URLs** (Trust Centers, Privacy Policies, Data Processing Addenda, and Subprocessor lists) verified on **December 16, 2026**.

**Interactive report, filterable table & charts:** https://www.incredible.one/research/ai-agent-privacy-index

## Key aggregate findings (n = 50 active tools)

| Metric | Result | Share |
|---|---:|---:|
| Hold SOC 2 Type II | 49 / 50 | 98% |
| Publicly hold ISO 27001 | 31 / 50 | 62% |
| Publish a public subprocessor list | 44 / 50 | 88% |
| Median subprocessors listed (among 44 public lists) | **22** (mean 23.3, range 2–52) | 25% list 30+ |
| Self-serve GDPR DPA available on all plans | 30 / 50 | 60% |
| Train models by default on free/starter tiers | 24 / 50 | 48% |
| Never train on paid/business tiers by default | 38 / 50 | 76% |
| EU data residency available by default | 7 / 50 | 14% |
| EU data residency optional / Enterprise | 26 / 50 | 52% |
| US-only data residency | 14 / 50 | 28% |
| Zero Data Retention (all plans) | 18 / 50 | 36% |

## Files

- `data/ai_agent_privacy_index_2026_12.csv` — Flat CSV (50 rows, sorted alphabetically)
- `data/ai_agent_privacy_index_2026_12.json` — Structured JSON with `source_urls` array per vendor
- `summary.json` — Pre-computed aggregate distributions
- `scripts/summarize.py` — Reproducible Python script to recompute all counts from `data/`

## Methodology

1. **Primary sources only:** Every field was recorded directly from live HTTP 200 official vendor documentation (Trust Centers, Privacy Policies, Terms of Service, DPAs, and Subprocessor pages) fetched on December 16, 2026. No third-party aggregator databases or secondary review sites were used.
2. **No guessing:** Where a vendor did not publicly disclose a certification, subprocessor list, retention guarantee, or residency option—or gated the document behind an NDA/login—the field is recorded as `Not publicly disclosed` or `No (Gated/NDA)` with `subprocessor_count: null`.
3. **Active tools only:** Three initially surveyed products (Limitless, Relay.app, Windsurf) were excluded after live verification showed they had discontinued standalone service or merged into another audited product; three active platforms (Activepieces, Cohere, CrewAI) were audited in their place to maintain 50 active, distinct tools.
4. **Neutral alphabetical order:** All 50 tools (including Incredible, audited under the same primary-source criteria) appear alphabetically.

---

## About this snapshot

- **Snapshot date:** December 16, 2026 (point-in-time archival snapshot).
- **Disclaimer:** All fields were recorded directly from publicly accessible primary documentation live on December 16, 2026. Vendor policies, certifications, subprocessors, pricing, and API tiers change over time—always consult each vendor's linked official documentation for current terms.
- **License:** Data under **CC-BY-4.0**, verification scripts under **MIT** (see `LICENSE`).
- **Publisher:** Published as open research by [Incredible](https://www.incredible.one/) (Norditech AB, Sweden), a desktop AI agent for Mac and Windows (SOC 2 Type II, ISO 27001, 7-day free trial).


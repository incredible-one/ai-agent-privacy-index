# What AI agents disclose about customer data (Dec 2026 Snapshot)

Most enterprise security reviews start with a SOC 2 badge, and in our audit of 50 active AI tools, 49 of them have one. On paper, the category looks mature. Dig into the actual terms, though, and the protections that matter most to European teams (default EU hosting, self-serve GDPR paperwork, and contractual no-training guarantees) are far rarer than a compliance badge suggests.

We audited 50 active AI agents, assistants, and workflow platforms across **533 live official URLs** (Trust Centers, Privacy Policies, Data Processing Addenda, and Subprocessor lists) on December 16, 2026.

**Interactive paper, figures & searchable appendix:** https://www.incredible.one/research/ai-agent-privacy-index

## Summary of findings (n = 50 active tools)

- **SOC 2 Type II is nearly universal (49 of 50), while ISO 27001 trails at 31 of 50.** Sixteen tools do not publicly verify ISO 27001, two list it as in progress, and one states it is not yet available.
- **Only 7 of 50 store customer data in the EU by default.** Another 26 offer EU residency as an optional setting or restrict it to enterprise contracts, 14 host exclusively in the United States, and 3 leave storage location undisclosed.
- **The median public subprocessor list names 22 third-party companies.** Across the 44 tools that publish a countable list, counts run from 2 to 52 (mean 23.3), and 11 list more than 30 companies. The remaining 6 either gate their list behind an NDA or do not publish one.
- **Default model training is common on entry plans, then shifts sharply on paid business tiers.** Of the 46 tools with a free or starter plan, 24 train on customer data by default (16 with an opt-out, 8 with no self-serve opt-out). Following those same 24 tools into paid business terms, 12 switch to no training by default, 10 keep default training with an opt-out, and 2 leave paid terms undisclosed. Across all 50 tools, 38 commit not to train by default on paid business tiers.
- **Self-serve GDPR paperwork and Zero Data Retention remain uneven.** Thirty providers let any customer accept a DPA self-serve (10 restrict DPAs to enterprise tiers, 7 supply them on request, and 3 publish no DPA terms). Eighteen offer a Zero Data Retention option on all plans, while 11 restrict ZDR to enterprise contracts and 16 do not publicly disclose retention guarantees.

| Control | Count (n = 50) | Share |
|---|---:|---:|
| SOC 2 Type II verified | 49 | 98% |
| Public subprocessor list | 44 | 88% |
| No default training (paid business tiers) | 38 | 76% |
| ISO 27001 verified | 31 | 62% |
| Self-serve GDPR DPA (all plans) | 30 | 60% |
| Zero Data Retention (all plans) | 18 | 36% |
| EU data residency by default | 7 | 14% |

## Files & verification

- `data/ai_agent_privacy_index_2026_12.csv` and `.json`: all 50 active tools in alphabetical order, each with live HTTP 200 `source_urls` and factual verification notes.
- `summary.json`: aggregate counts.
- `scripts/summarize.py`: recomputes every aggregate figure directly from `data/`.

Three initially surveyed products that had discontinued standalone service or merged into another audited platform were replaced with three active tools so all 50 rows reflect distinct active products. The publisher's product (Incredible) is audited under the same primary-source criteria and listed alphabetically.

---

## About this snapshot

- **Snapshot date:** December 16, 2026 (point-in-time archival snapshot).
- **Disclaimer:** Every field was measured from publicly accessible primary sources on December 16, 2026. Vendor policies, certifications, pricing, `robots.txt` rules, and extension manifests change over time; check the linked official URLs for current terms.
- **License:** Data under **CC-BY-4.0**, verification scripts under **MIT** (see `LICENSE`).
- **Publisher:** Published as open research by [Incredible](https://www.incredible.one/) (Norditech AB, Sweden), a desktop AI agent for Mac and Windows with SOC 2 Type II and ISO 27001 certification and a 7-day free trial.


# AI Agent Privacy & Subprocessor Index (December 2026 Snapshot)

Primary-source archival audit of privacy controls, certifications, public subprocessor lists, training defaults, zero-data-retention guarantees, and EU data residency across **150 active AI work and automation tools** (1,065 live official URLs verified on December 16, 2026).

Full interactive report and downloadable figures: https://www.incredible.one/research/ai-agent-privacy-index

## Key Aggregate Findings (n = 150)

- **SOC 2 Type II vs. ISO 27001:** 144 of 150 tools (96.0%) report SOC 2 Type II certification, while 85 (56.7%) publicly verify ISO 27001.
- **Default EU residency:** Only 11 of 150 tools (7.3%) store customer data in the EU by default. Another 81 (54.0%) offer optional or Enterprise EU residency, 46 (30.7%) host exclusively in the United States, and 12 leave hosting location undisclosed.
- **Subprocessor footprint:** 127 of 150 (84.7%) publish a public subprocessor list (17 gate lists behind an NDA/request portal and 6 do not disclose one). Across 110 countable public lists, the median vendor names **21.5 subprocessors** (mean 23.1, range 2 to 101; 25 list more than 30).
- **Starter vs. paid training defaults:** Among the 126 tools offering a free or starter plan, 58 (46.0%) train on user data by default (40 with an opt-out, 18 without a disclosed self-serve opt-out). Tracking those 58 tools into paid business plans, 26 switch to no training by default while 30 retain default training (24 with opt-out, 6 without). Across all 150 tools, 110 (73.3%) commit not to train on paid business plans by default.
- **GDPR DPAs and ZDR:** 91 of 150 (60.7%) offer a self-serve GDPR DPA across all plans, and 49 (32.7%) offer zero data retention across all plans (27 more gate ZDR to Enterprise).

## Files

- `data/ai_agent_privacy_index_2026_12.csv` (150 tools, alphabetical)
- `data/ai_agent_privacy_index_2026_12.json`
- `data/summary.json`

## Scope and License

Point-in-time archival snapshot taken December 16, 2026 from public primary sources only (zero internal Incredible user data). Policies and subprocessor lists change over time; verify current terms via the linked official URLs.

Dataset licensed under **CC-BY-4.0** (attribution to Incredible, https://www.incredible.one/research/ai-agent-privacy-index).

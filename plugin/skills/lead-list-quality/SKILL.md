---
name: lead-list-quality
description: Import, clean, suppress, deduplicate and prioritize a company or business-contact CSV/JSON list with source IDs and provenance preserved. Use for lead-list hygiene or export review; local file work needs no account or new collection.
---

# Lead List Quality

Apply the [shared operating contract](../lead-engine/references/operating-contract.md) before acting.


Read [record contract](../lead-engine/references/record-contract.md) and prospecting framework. Agree account/contact/branch grain from the request. Inspect actual file structure and deliberately map source fields. Do not assume every source’s `url` is the company website or every email is deliverable.

Normalize domains and exact emails, preserve distinct contacts/branches, apply suppression/disqualifiers, resolve conflicts and check evidence/date coverage. Missing domain/address remains in manual review. Do not deduplicate unrelated businesses by similar names. Do not mix summary/error records into leads.

For supplied CSV/JSON or saved runs, follow the [local mapping workflow](../lead-engine/references/local-data-workflow.md) to create canonical rows, companion provenance, suppression and a private report. Opaque `record_id` joins survive sorting/deduplication. Then apply the quality rules in the [record contract](../lead-engine/references/record-contract.md) with the host's own file tools and write `report.json` (buckets, counts, reasons) plus an optional `leads.csv`. A sendable-only CSV keeps only qualified rows with validator-backed valid emails. None of this needs login or a collection allowance, makes network calls or verifies addresses.

Preserve required external IDs and provider-specific enrichment/validation detail in a companion mapping before reducing rows to canonical fields. Join by reviewed stable identity after deduplication, never row position; include that mapping in enrichment/CRM handoffs.

Also preserve contact-use basis, consent provenance where applicable and opt-outs in that mapping. Apply explicit opt-outs through suppression before scoring; use disqualifiers if no stable suppression key exists. Technical email-ready/sendable-only results do not evaluate permission to message and must not be presented as a recipient audience. Return unresolved eligibility as unknown alongside quality results.

Review notes/evidence for irrelevant private data before exporting. Escape formula-leading cells in CSV. Report qualified/review/excluded counts, duplicates, suppressed rows, email-quality distribution, scoring rationale and missing fields. Preserve original source files.

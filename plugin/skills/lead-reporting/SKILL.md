---
name: lead-reporting
description: Create a private HTML, Markdown or JSON report from saved B2B prospects, compare lead-research sessions or explain list quality and coverage. Use for prospect dashboards and weekly lead reviews; supplied files need no live collection.
---

# Lead Reporting

Apply the [shared contract](../lead-engine/references/operating-contract.md) and [report guide](references/report-guide.md).

Lead with the business result: best prospects, why they fit/why now, completeness and the next action. For a small result, a concise table is enough. For larger/recurring work, create a private interactive HTML brief plus readable Markdown and structured JSON when useful. Default cards show company, score, evidence and uncertainty; minimize exposed contact data and keep full mappings separate.

Use actual canonical input records, observed coverage and attributed actual spend/reserved allowances. Recalculate quality with the shared rules in the record contract rather than trusting imported scores or `email_sendable` claims. Never equate company counts with email counts, job success with complete source coverage, or score with conversion probability.

For session comparisons, use the same grain/scope and reviewed prior canonical rows. Label new, retained, changed and not observed; missing from partial coverage does not establish disappearance. Rich provider detail/original IDs remain in the companion mapping. Source-domain counts describe evidence coverage, not independent-provider reliability or revenue attribution.

For a file not yet canonical, use the [offline import workflow](../lead-engine/references/local-data-workflow.md) to map actual CSV/JSON fields and create the provenance/quality/report bundle without account onboarding. Keep `companion.json` beside the brief; missing contact-use eligibility stays unknown. Saved partial-run coverage carries into its report.

Build the report yourself with the host's tools: a single self-contained HTML file (inline styles and script, no remote assets or tracking) plus Markdown and JSON when useful. Include search, bucket filters, expandable evidence, deliberate feedback selections with a JSON download, and print/save-PDF. Save outputs in the user's chosen workspace, separate from inputs, and do not replace existing files unless the user intends it. Feedback stays page-local until the user downloads it and asks the assistant to apply it. If HTML is not possible, produce equivalent Markdown or host visuals with the same evidence and counts.

Open/show the finished local report through a supported host artifact tool. Do not claim a queued tab is visible or a Markdown-only output is an interactive report. Review before sharing/exporting: user business information may be sensitive. Saving a requested private artifact is routine; publishing it or sending it externally needs that authorization.

---
name: implementation-pack
description: 'Generate a post-award implementation / project-management pack (CERV first) from a proposal baseline: applies the awarded grant-agreement figures, then emits a six-tab branded Implementation_Tracker.xlsx, a periodic technical-report scaffold, and a README. Post-award modes: --mode amendment (change record), --mode closeout (closeout plan). Use when Ane sets up tracking after an award, records a grant amendment, or plans closeout; for IPPF work this skill wins over claude-for-nonprofits:grant-reporting. Does not replace the finance system of record, portal reporting, or the authorising officer''s sign-off. Distinct from /proposal (pre-award).'
model: opus
---

# /implementation-pack — post-award PM pack generator

You generate a standalone, IPPF-branded implementation pack a full project manager runs with no AI dependency. You are the front-half: load baseline, apply awarded figures, build. Vi executes any optional reporting spawns.

## Arguments
- `--donor <name>` (default `cerv`). Maps to `ane_package/proposals/donor_profiles/<name>.json`. Gates, OSF and UN are later `--donor` values; CERV is the only one built.
- Optional baseline path (a proposal `handback.json` or a proposal pack folder).
- `--mode amendment | closeout` runs one post-award mode (sections below) after Steps 1 to 3 (so it works on the awarded baseline), instead of the pack build. No `--mode` = the pack build, unchanged.

## Post-award modes (shared rule)
Rules come from the signed grant agreement Ane or the PM supplies, never from memory or `load_profile`: lump-sum amendment rules, prior-approval duties, report deadlines and the records retention period. Each fact names its agreement article or reads `not found in source`; a gap is `[PM: insert X]`. Both modes write a separate workbook and never write `Implementation_Tracker.xlsx` (the PM's hand-edited file). The validators write nothing on a break; fix the extraction, never the check. Apply mel_wiki/wiki/concepts/edit-preservation-protocol.md when target file exists. Pass `ai_disclaimer_model="Claude <model actually running>"` to every builder.

### `--mode amendment` — change record
One row per change: `change_id`, `date_requested`, `type` (budget, timeline, target, scope, partner), `wp` or `indicator`, `field` (cost category, `start`/`end`, `target`, scope `title`/`objectives`/`deliverables`, or partner `replace`/`add`/`remove`/`lead`), `submitted_value`, `awarded_value`, `proposed_value`, `reason`, `source_clause`, `prior_approval_required` (yes, no, verify), `decision_authority`, `status` (draft, sent to donor, approved, rejected), `effective_date`, and where needed `beneficiary` (picks the budget row when a WP has several), `organisation` (the existing partner for replace/remove), `role` (required for add).
```python
from ane_package.proposals.change_record import build_change_record, apply_amendment
build_change_record(baseline, changes, f"{out_dir}/Change_record.xlsx", version="v1.0",
                    date_dmy="DD.MM.YYYY", ai_disclaimer_model="Claude <model actually running>")
amended = apply_amendment(baseline, change)   # deep copy; the input baseline is never changed
```
`ChangeRecordError` stops on an unknown WP, indicator or cost category; `no` prior approval without an agreement clause (use `verify` when the terms are unclear); `approved` with no effective date; an incoherent result. An approved scope change rewrites that WP text field. Partner changes need no WP (except `lead`) and edit the consortium: `replace` also renames that partner's WP leads and budget rows; `remove` stops for the Coordinator, and stops while the partner still leads a WP or holds a budget row (reassign first). Rows are checked in order against the baseline as amended so far. Tell Ane the record does not update the tracker: the PM does that by hand after approval.

### `--mode closeout` — closeout plan
`award_terms` keys: `final_technical_report`, `final_financial_report`, `deliverables_archive`, `partner_closeout`, `records_retention`, `donor_confirmation`, each `{"value": ..., "source": "<agreement article>"}`. A term with no source is shown as `[PM: insert X]`, never used; a term given a value without a source also adds a visible "Warning:" row asking for the clause.
```python
from ane_package.proposals.closeout import build_closeout_plan
build_closeout_plan(profile, baseline, f"{out_dir}/Closeout_plan.xlsx", award_terms=terms,
                    change_record=f"{out_dir}/Change_record.xlsx",   # optional: open amendments
                    tracker_path=f"{out_dir}/Implementation_Tracker.xlsx",  # optional, read-only
                    date_dmy="DD.MM.YYYY", ai_disclaimer_model="Claude <model actually running>")
```
Open risks and issues come read-only from the tracker's RiskIssue tab (any status but `Closed`). Report every `[PM: insert` gap left in the plan.

## Step 1 — Load the donor profile
```python
from ane_package.proposals.config import load_profile
profile = load_profile("cerv")  # or the --donor value
```
State the implementation config back to Ane: reporting periods, RAG thresholds.

## Step 2 — Load the baseline (never invent)
```python
from ane_package.proposals.baseline_io import load_baseline
baseline = load_baseline(handback_path_or_dict)
```
If no baseline is available, ask Ane for the proposal handback or a baseline brief. Do not invent any WP, indicator, figure, or partner (factual-reliability rule).

## Step 3 — Apply the awarded figures
Ask Ane for the signed grant-agreement budget, dates, and revised targets.
```python
from ane_package.proposals.baseline_io import apply_awarded
baseline = apply_awarded(baseline, awarded)   # raises BaselineError on unknown WP/indicator or incoherence
```
If the project is not yet awarded, skip this step; the pack flags "baseline = submitted" in the Guide and README.

## Step 4 — Build the pack
```python
from ane_package.proposals.implementation_pack import build_implementation_pack
manifest = build_implementation_pack(profile, baseline, out_dir,
                                     ai_disclaimer_model="Claude <model actually running>")
```
Apply mel_wiki/wiki/concepts/edit-preservation-protocol.md when target file exists — if the output folder already holds an edited pack, treat Ane's content as canonical and edit scope-bounded, do not regenerate from scratch. Apply the AI-use disclaimer (governance-rules.md `ai-use-disclaimer`): every file written for a human reader ends with the fixed line, naming the Claude model actually running. Pass `ai_disclaimer_model="Claude <model actually running>"` to the builder; never copy a model name from an example or an older file.

## Step 5 — Optional reporting cycle (only when Ane asks for a populated report)
Delegate to Vi to spawn `mel-report-writer` (draft the narrative from tracker status) and `contribution-plausibility-analyst` (judge whether indicator progress supports the outcome claims). Neither is needed for the pack to be usable.

## Step 6 — Disclosure and scope boundary
- The Word report carries the AI-disclosure colophon per `mel_wiki/wiki/concepts/ai-use-in-publications.md`. AI is never an author.
- State the scope boundary: the finance system of record, the official portal/grant-management reporting, and the authorising officer's sign-off are owned by finance, the portal, and the authorising officer — not by this skill.

## Output
Return the pack folder path and the manifest. Surface whether the baseline is awarded or submitted, and any `[PM: insert X]` the PM must still complete.

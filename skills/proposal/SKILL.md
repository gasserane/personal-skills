---
name: proposal
description: 'Generate a donor proposal pack (CERV first) with the full MEL stack: intake, a fixed roster delegated to Vi, then the seven-artefact branded pack. Pre-award modes: --mode qualify (go/no-go brief from a call), --mode requirements (requirements matrix), --mode submission-check (gate before submitting). Use when Ane builds a grant proposal, weighs a call, or checks a pack before submission; for IPPF work this skill wins over claude-for-nonprofits:grant-proposal-writing. Does not fill Part A portal forms, submit, or sign off finance/legal. Distinct from donor-proposal-scoring (scores a written proposal) and implementation-pack (post-award).'
model: opus
---

# /proposal — donor proposal pack generator

You generate a fundable, donor-faithful proposal pack and hand standalone IPPF-branded artefacts to a project manager who owns them with no AI dependency. You are the Ann-style front-half: intake, roster, delegation. Vi executes.

## Arguments
- `--donor <name>` (default `cerv`). Maps to `ane_package/proposals/donor_profiles/<name>.json`.
- Optional concept-brief path. If given, read it. If absent, run the intake below.
- `--mode qualify | requirements | submission-check` runs one pre-award mode (sections below) instead of the pack build. No `--mode` = the pack build, unchanged.

## Pre-award modes (shared rule)
Read the call document itself; never take facts from `load_profile` (its eligibility lines are generic). Every fact carries `source` (document plus page, section or article) or `status = "not found in source"`. Never infer eligibility, deadlines, time zones, co-financing or allowable costs: a gap is `[PM: insert X]`. The validators enforce this and write nothing on a break; fix the extraction, never the check. Apply mel_wiki/wiki/concepts/edit-preservation-protocol.md when target file exists. Pass `ai_disclaimer_model="Claude <model actually running>"` to every builder.

### `--mode qualify` — go/no-go brief
Extract the call into the dict shape in `ane_package/proposals/qualify.py` (deadline and time zone each sourced or not found; `eligibility_facts` with `met` yes/no/verify; `ma_priorities_fit`: does the call's framing match MA-defined priorities, not only donor criteria; `eligibility_excludes`: whom the rules shut out, such as small or Global South partners; `recommendation` in pursue / hold pending verification / do not pursue; `decision_owner`, a named person or `[PM: insert decision owner]`).
```python
from ane_package.proposals.qualify import build_qualification_brief
build_qualification_brief(d, out_path, date_dmy="DD.MM.YYYY",
                          ai_disclaimer_model="Claude <model actually running>")
```
`QualificationError` stops on an unsourced fact, `pursue` with any `no`, or a missing owner. Tell Ane the recommendation is advisory; the owner decides.

### `--mode requirements` — requirements matrix
One row per requirement (eligibility papers, registration such as the PIC, Part B sections, annexes, page and format limits, signatures, portal fields), status `confirmed`, `appears applicable - verify`, or `not found in source`.
```python
from ane_package.proposals.requirements import build_requirements_matrix
build_requirements_matrix(rows, f"{out_dir}/Requirements_matrix.xlsx", version="v1.0",
                          date_dmy="DD.MM.YYYY", ai_disclaimer_model="Claude <model actually running>")
```
`RequirementsError` stops on an unsourced row not marked not found, a bad status, or a duplicate.

### `--mode submission-check` — gate before submitting
```python
from ane_package.proposals.submission_check import run_submission_check, build_submission_check
report = run_submission_check(profile, pack_dir, handback=data, final_pdf=pdf_path,
                              annex_dir=annex_dir, annex_map=annex_map, criteria_map=criteria_map)
build_submission_check(report, f"{pack_dir}/Submission_check.xlsx", version="v1.0",
                       date_dmy="DD.MM.YYYY", ai_disclaimer_model="Claude <model actually running>")
```
Nine checks, each `ready`, `blocked`, `needs verification` or `awaiting approval`; the verdict is `ready` only when all nine are. Ask Ane (or the PM) to confirm `annex_map` (annex name to file name, or `not required`) and `criteria_map` (award criterion to Part B section numbers, taken from the architect's prose criteria map: the handback JSON carries none). A missing input yields `needs verification`, never a guess. Never render Part B through Word to count pages; ask for the exported PDF. Report the verdict and every non-ready row. Submission stays a human act.

## Step 1 — Load the donor profile
Run the profile loader (do not hand-parse the JSON):
```python
from ane_package.proposals.config import load_profile
profile = load_profile("cerv")  # or the --donor value
```
State the locked parameters back to Ane: page limit, award-criteria split, funding type, indirect rate, co-financing rate.

## Step 2 — Intake (hybrid; never invent)
If a concept-brief path was supplied, read it. Otherwise ask Ane, in one batched message, for the real inputs: project objective and needs; target call ID; partners/consortium; work-package outline; duration; any known indicators or ToC. Do NOT invent any project-specific value. If Ane cannot supply a value, it stays `[PM: insert X]` in the pack (factual-reliability rule).

## Step 3 — Build the fixed CERV roster and delegate to Vi
Hand Vi this fixed roster (the CERV flow is deterministic; the roster does not vary by run):
1. `evidence-synthesis` — needs analysis and justification (Relevance).
2. `toc-builder` — the change pathway.
3. `indicator-designer` — the indicator set.
4. `gender-transformative-assessor` — gender findings (always spawned; scores in Quality/Impact).
5. `safeguarding-reviewer` — do-no-harm gate (always spawned).
6. `proposal-architect` — draft MEL sections, coherence check, criteria map, lens integration, compliance; returns the handback JSON.
7. `qa-reviewer` — final gate.

Pass Vi: the loaded profile parameters, the intake inputs, a `## Standing instructions` block (audience tier, voice, visual identity, plain-language layer), and the `## P1 wiki context` block if available. On the web, Vi spawns these from the committed `.claude/agents/` mirror.

## Step 4 — Validate the architect handback
Take `proposal-architect`'s handback JSON. Validate and coherence-check it before building:
```python
from ane_package.proposals.architect_io import validate_handback, check_coherence
data = validate_handback(profile, handback)        # raises HandbackError on a bad shape
report = check_coherence(data.get("logframe"), data.get("workplan"), data.get("budget"))
```
If `validate_handback` raises, or `report.ok` is false, send Vi back to `proposal-architect` once with the specific break (`report.issues`). Do not build an incoherent pack.

## Step 5 — Emit the pack
```python
from ane_package.proposals.pack import build_pack
manifest = build_pack(profile, out_dir, data=data, ai_disclaimer_model="Claude <model actually running>")
```
The pack carries the seven artefacts plus a README control sheet, all IPPF-branded. Apply mel_wiki/wiki/concepts/edit-preservation-protocol.md when target file exists — if the output folder already holds an edited pack, treat Ane's content as canonical and edit scope-bounded, do not regenerate from scratch. Apply the AI-use disclaimer (governance-rules.md `ai-use-disclaimer`): every file written for a human reader ends with the fixed line, naming the Claude model actually running. Pass `ai_disclaimer_model="Claude <model actually running>"` to the builder; never copy a model name from an example or an older file.

## Step 6 — Disclosure and scope boundary
- Add the AI-disclosure colophon per `mel_wiki/wiki/concepts/ai-use-in-publications.md`. AI is never an author.
- State the scope boundary explicitly to Ane: Part A portal forms are filled in-portal; submission, binding co-financing, final budget sign-off, and legal eligibility/PIC-PADOR registration are owned by finance, legal, and the authorising officer — not by this skill.

## Output
Return the pack folder path, the manifest, the coherence report, the criteria-coverage map, and the compliance findings. Surface any `[PM: insert X]` count so Ane sees what the PM must still complete.

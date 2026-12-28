# Changelog — gasserane/personal-skills

All notable changes to the Ann / Vi / Li / Researcher skill set are documented here.

## [2026-12-29] — publish: toc-builder

**Skills affected:** toc-builder

### toc-builder
- **What changed:** Mayne (2019) is cited for the contribution question only; Step 5 on alternative explanations now cites Ton et al. (2026)
- **Why:** Mayne (2019, p. 175) calls the term rival explanations inappropriate in the context of complex causality
- **Before/after verdict:** same: AI reviewer verdict, delegated by Ane (blind, fresh agent, no access to the key): same structure, pathway and riskiest assumption; differences are normal variation between two runs. Both exceed the 1,200-word limit. (run 2026-12-29); colleague-condition test NOT RUN, skipped by the owner: citation correction only, no change to the workflow

## [2026-12-28] — correction: what Mayne (2019) says about contribution analysis

**Skills affected:** ane-voice, mel-framework-citation, toc-builder

- **Change:** the three skills no longer credit Mayne (2019) with ruling out rival explanations. The example sentences now name his own move, which is checking the theory of change against evidence. toc-builder cites Ton et al. (2026) for alternative explanations.
- **Change:** mel-framework-citation gave a wrong title and journal for Mayne (2019). It now cites "Revisiting contribution analysis", *Canadian Journal of Program Evaluation* 34(2).
- **Why:** Mayne calls the term "inappropriate in the context of complex causality" (2019, p. 175). Both texts were read on 2026-12-28.
- **Still to do:** toc-builder on claude.ai needs a new upload.

## [2026-12-28] — procedure: srhr-map, moving to a new data year

**Skills affected:** srhr-map

- **Change:** new section "Moving to a new data year" in `SKILL.md`: ten steps from reading the new source to going live, including the evidence check workbook, which `publish.py check` does not read.
- **Why:** the first change of data year was done by hand, because the skill did not describe it.

## [2026-12-28] — data year: srhr-map moves to 2025 HIV rates

**Skills affected:** srhr-map

- **Change:** `RATE_YEAR` is 2025 and `TREND_BASE_YEAR` is 2016 in `register_deck_check.py`. The 2026 ECDC/WHO report starts its rate table in 2016. The test fixtures move with the two constants.
- **Use:** decks and registers that still hold 2024 rates now fail `publish.py check`. This is expected.

## [2026-12-27] — note: claims in the five imported skills checked

**Skills affected:** indicator-designer, rfp-digital-services, tech-contract-development-general, tech-proposal-review-general

- **Result:** no text changed. The dated legal claims and the WHO/UNFPA reference match the sources below. This closes the "not re-verified at import" remark in the entries of the same date.
- **EU AI Act:** Article 50 applies from 2 August 2026; systems already on the market had until 2 December 2026 for Article 50(2). Annex III duties apply from 2 December 2027. Sources: [AI Act Service Desk timeline](https://ai-act-service-desk.ec.europa.eu/en/ai-act/timeline/timeline-implementation-eu-ai-act); [Regulation (EU) 2026/1744](https://eur-lex.europa.eu/eli/reg/2026/1744/oj), recital 40.
- **GDPR Article 33:** 72 hours is the controller's deadline; the processor reports "without undue delay" ([text](https://gdpr-info.eu/art-33-gdpr/)). A change to 96 hours is a proposal, not law (secondary sources only).
- **Standard contractual clauses:** [Implementing Decision (EU) 2021/914](https://eur-lex.europa.eu/eli/dec_impl/2021/914/oj) is in force.
- **Belgian software rights:** writing, modes of exploitation, scope, fee and duration are required when the author is a natural person ([economy ministry](https://economie.fgov.be/en/themes/intellectual-property/intellectual-property-rights/copyright-and-related-rights/copyright/intellectual-property-software/creation-computer-program/can-author-software-transfer)). An employer owns the rights in software its employees create, unless agreed otherwise. The page does not cover vendors that are companies; that sentence in the skill is drafting advice.
- **WHO and UNFPA (2008):** title and year match the [WHO page](https://www.who.int/publications/i/item/9789241596831).
- **ICPD30:** the skill describes the 2024 declaration without its formal title, *Declaration on the occasion of the thirtieth anniversary of the International Conference on Population and Development*. The title comes from a search result; the UN page did not load.

## [2026-12-27] — publish: tech-proposal-review-general

**Skills affected:** tech-proposal-review-general

### tech-proposal-review-general
- **What changed:** AI and data-transfer checks; step references corrected to Step A1
- **Why:** Ane edited the skill on claude.ai on 2026-12-27; the repo takes the live text so a later upload cannot undo it
- **Before/after verdict:** no compare and no colleague test: text imported from the live claude.ai copy on Ane's go (2026-12-27); legal and citation content not re-verified at import

## [2026-12-27] — publish: tech-contract-development-general

**Skills affected:** tech-contract-development-general

### tech-contract-development-general
- **What changed:** AI components section, Belgian software-rights wording, transfers outside the EEA, 24-hour vendor breach notice
- **Why:** Ane edited the skill on claude.ai on 2026-12-27; the repo takes the live text so a later upload cannot undo it
- **Before/after verdict:** no compare and no colleague test: text imported from the live claude.ai copy on Ane's go (2026-12-27); legal and citation content not re-verified at import

## [2026-12-27] — publish: rfp-digital-services

**Skills affected:** rfp-digital-services

### rfp-digital-services
- **What changed:** AI question block and AI requirements; Word output uses ippf-brand instead of Book Antiqua
- **Why:** Ane edited the skill on claude.ai on 2026-12-27; the repo takes the live text so a later upload cannot undo it
- **Before/after verdict:** no compare and no colleague test: text imported from the live claude.ai copy on Ane's go (2026-12-27); legal and citation content not re-verified at import

## [2026-12-27] — publish: mel-discipline

**Skills affected:** mel-discipline

### mel-discipline
- **What changed:** data safety line in Gate 1; working-brief and publication register replace the Tier 1 and Tier 2 labels in the built-in defaults
- **Why:** Ane edited the skill on claude.ai on 2026-12-27; the repo takes the live text so a later upload cannot undo it
- **Before/after verdict:** no compare and no colleague test: text imported from the live claude.ai copy on Ane's go (2026-12-27); legal and citation content not re-verified at import

## [2026-12-27] — publish: indicator-designer

**Skills affected:** indicator-designer

### indicator-designer
- **What changed:** safety condition for sensitive characteristics; WHO and UNFPA (2008) and ICPD30 references corrected
- **Why:** Ane edited the skill on claude.ai on 2026-12-27; the repo takes the live text so a later upload cannot undo it
- **Before/after verdict:** no compare and no colleague test: text imported from the live claude.ai copy on Ane's go (2026-12-27); legal and citation content not re-verified at import

## [2026-11-04] — publish: session-wrap-up

**Skills affected:** session-wrap-up

### session-wrap-up
- **What changed:** new organisation skill: one handoff note to close a chat or Claude Code session and continue in a new one (v3, headings and tables)
- **Why:** colleagues stay in long, slow chats to keep the thread; this replaces /clear in chat: wrap up, open a new chat, paste the note
- **Before/after verdict:** better: MORE COMPREHENSIVE (very close to B) (run 2026-11-04-3); colleague-condition test NOT RUN, skipped by the owner: owner chose to publish on 2026-11-04 to close the thread; v3 won the third blind read, closely, and that read was partly unblinded by the (new) marker only the skill writes

## [2026-10-14] — publish: tech-proposal-review-general

**Skills affected:** tech-proposal-review-general

### tech-proposal-review-general
- **What changed:** reword dangling cross-skill pointers to name Claude Code as where the three procurement skills run
- **Why:** on claude.ai the pointed-at skills do not exist; found by the Desktop MEL project 2026-10-14
- **Before/after verdict:** trivial, no compare

## [2026-10-14] — publish: rfp-digital-services

**Skills affected:** rfp-digital-services

### rfp-digital-services
- **What changed:** reword dangling cross-skill pointers to name Claude Code as where the four procurement skills run
- **Why:** on claude.ai the pointed-at skills do not exist; found by the Desktop MEL project 2026-10-14
- **Before/after verdict:** trivial, no compare

## [2026-10-11] — publish: toc-builder

**Skills affected:** toc-builder

### toc-builder
- **What changed:** rev2: corrected Mayne 2019 and van Eerdewijk 2017 citations; failure-response column in the evidence plan; Mermaid pathway plus plain-text reading; gatekeeper backlash risk; month-1 power mapping milestone
- **Why:** Blind read 2026-10-11 preferred the draft over the original (BETTER); colleague test on claude.ai ran toc-builder-draft and passed
- **Before/after verdict:** better: Comprehensive; but make sure that the output is also provided in a word format with IPPF visual identity and a user friendly rendering of mermaide chart (run 2026-10-11)

## [2026-10-10] — publish: indicator-designer

**Skills affected:** indicator-designer

### indicator-designer
- **What changed:** rev3: web verification default, cite only what an indicator rests on, limits section, mechanism table, AI-use line
- **Why:** Task 20 Release 2: blind read preferred the draft, colleague test passed on claude.ai
- **Before/after verdict:** better: comprehensive (run 2026-10-09-2)

## [2026-10-09] — system-audit: retire the portables-parity axis

**Skills affected:** system-audit

### system-audit
- **What changed:** Step 7 no longer runs `scripts/check_portables_parity.py`, and `portables-drift` is gone from the axis list. The script is deleted.
- **Why:** mel-discipline's `portables/` folder was removed when it moved to `org/` (skills-distribution Task 15), so no skill has one. The script printed `PASS (0 finding(s))` over an empty set and could never fail. claude.ai copies are now checked by `python tools/publish.py verify <name>` and the SessionStart freshness hook.

## [2026-10-09] — publish: tech-proposal-review-general

**Skills affected:** tech-proposal-review-general

### tech-proposal-review-general
- **What changed:** narrowed description
- **Why:** trigger collision with selection-toolkit and procurement-offer-review
- **Before/after verdict:** trivial, no compare

## [2026-10-09] — publish: tech-contract-development-general

**Skills affected:** tech-contract-development-general

### tech-contract-development-general
- **What changed:** narrowed description
- **Why:** trigger collision with rfp-digital-services and tech-proposal-review-general
- **Before/after verdict:** trivial, no compare

## [2026-10-09] — publish: rfp-digital-services

**Skills affected:** rfp-digital-services

### rfp-digital-services
- **What changed:** narrowed description
- **Why:** trigger collision with tor-procurement and selection-toolkit
- **Before/after verdict:** trivial, no compare

## [2026-10-09] — publish: mel-discipline

**Skills affected:** mel-discipline

### mel-discipline
- **What changed:** one text for all surfaces
- **Why:** decision 6; Release 1
- **Before/after verdict:** better: comprehensive, well structured, clear and actionable language (run 2026-10-09-2)

## [2026-10-08] — Vendor six mattpocock skills

**Skills affected:** wayfinder, grilling, grill-me, grill-with-docs, domain-modeling, setup-matt-pocock-skills (new here)

- Copied from Ane's laptop copies, which match no single upstream commit (local wayfinder rule, local disable-model-invocation flips). Each folder carries the MIT LICENSE and an UPSTREAM.md with its base commit.
- Effect: the SessionStart installer now restores them on the laptop, on a migrated device and in web sessions.

## [2026-10-06] — mel-discipline: team portable v1.0

**Skills affected:** mel-discipline

### mel-discipline
- **New portable `portables/mel-discipline-team/SKILL.md`.** Team release v1.0 for IPPF colleagues, shipped as `mel-discipline.zip` with `RELEASE-NOTES.md` (claude.ai upload via Customize > Skills). Differs from `SKILL.md` in 7 lines: the qa-gate, CLAUDE.md-tier, and MEL Wiki / library references became generic wording, the register rule is spelled out in Gate 1 and Gate 4 check 6, and the maintenance note became a version line. The five gates are unchanged.
- **Maintenance note updated** to name the third variant and to correct the parity claim: `/system-audit` has no portables check, so the 2026-07-07 entry's "version parity is a `/system-audit` check item" was not true. Parity stays manual until a check is added.
- **Personal claude.ai zip retired** (`portables/mel-discipline-claude-ai.zip` removed). claude.ai cannot reach CLAUDE.md, the MEL Wiki or the library, so the team version is the better upload for Ane too; it is now her claude.ai copy as well as the colleagues'. Maintenance note updated to two variants.

### system-audit
- **New Step 7 axis: portables parity** via `scripts/check_portables_parity.py`. Zips under `portables/` must match `SKILL.md`; a `*-team` copy may differ only on personal-setup lines. Tested red on a seeded stale zip and a seeded gate edit, green on the repo.

## [2026-07-07] — New skill: mel-discipline (five-gate working discipline, pre-Fable-sunset extraction)

**Skills affected:** mel-discipline (new)
**System-level additions:** pre-verdict checklists in `~/.claude/agents/{mel-framework-architect,data-analysis-specialist,inferential-analysis-specialist}.md`; hyperlink verification check in `qa-reviewer.md`; dimension coverage rule in `safeguarding-reviewer.md` (claude-config repo, not this repo)

### mel-discipline
- **New skill.** Encodes the five-gate working discipline (scope → evidence → adversarial reasoning → verify before done → faithful reporting) so Opus/Sonnet-class models hold the top-tier rigour bar after the Fable model sunset (2026-07-08).
- **TDD-built.** Baseline pressure test (Sonnet, deadline pressure) produced plausible-but-unverified citations, body em-dashes, and no adversarial pass. The with-skill run fixed 4 of 5 failures. The surviving loophole (checklist theater: asserted em-dash PASS over 5 actual hits) was closed in REFACTOR with the perform-not-assert rule.
- **`portables/`** carries the claude.ai surface variants: upload zip (`mel-discipline-claude-ai.zip`), personal-preferences block, Project custom-instructions text. Regenerate all from SKILL.md on every change; version parity is a `/system-audit` check item.

## [2026-06-19] — New skill: grill-mel (MEL-aware grilling)

**Skills affected:** grill-mel (new)

### grill-mel
- **New skill.** A relentless one-question-at-a-time interview that stress-tests a MEL/SRHR design (ToC, evaluation, indicator set, results framework, proposal angle, learning question) before drafting. The MEL-aware sibling of Matt Pocock's generic `grilling` skill.
- Walks ten MEL branches (purpose-and-use, audience-and-tier, outcome altitude, tested-vs-untested assumptions, attribution-vs-contribution, OECD-DAC six-criteria coverage, indicators-and-disaggregation, substantive lens application, data-gaps-and-feasibility, evidence-and-sources).
- Recommends an answer for every question; applies Tier 1 voice (plain English, translatability, no em-dashes); probes from three perspectives on contested branches; enforces the factual-reliability rule (flag-and-ask, never invent a fact about IPPF/MAs/contacts); hands off to `/toc-builder`, `/indicator-designer`, `/evidence-synthesis`, `/proposal`, or `/ann` rather than drafting itself.

**Why:** On 2026-06-19, five Matt Pocock engineering skills were reviewed and installed. Their grilling/domain skills are code-shaped; Ane's work is ~90% non-code MEL/SRHR. `grill-mel` ports the interview discipline onto the MEL branches that decide whether a design survives scrutiny. Routing between `grill-mel`, `/ann`, `brainstorming`, and the generic `grilling` is laned in the work-folder `CLAUDE.md` § Skill routing.

---

## [2026-04-29] — Verified hyperlinks + recency check on every cited source

**Skills affected:** mel-framework-citation
**System-level additions:** `~/.claude/CLAUDE.md` Citation Standards section (user-level, not in this repo); `agent-improvements/{ann,vi,researcher}-overlay.md` STANDING PREFERENCE entries (in work-folder repo, not in this repo)

### mel-framework-citation
- **New `## Hyperlink and recency protocol` section** — six-step verification protocol covering citation list assembly, recency check against current authoritative editions, URL verification via WebSearch/WebFetch, preference order for hyperlink targets (publisher canonical → direct PDF → institutional repository → PubMed/PMC; aggregators supplementary only), explicit unverified-URL flagging, and recency-exception statements
- **New `### Citation correction discipline` subsection** — requires in-line correction when WebSearch surfaces inaccurate citations drafted from memory; forbids publishing unverified citations to keep drafts tidy
- **Updated `## Output` section** — every citation in the `## Sources` section now requires a verified hyperlink to the canonical publisher page; unverified citations must be flagged explicitly

**Why:** On 2026-04-29 paragraph-transformation work, two citation errors (UNFPA 2024 misnamed; migrant-health attribution overconfident) only surfaced because per-source WebSearch verification was run. Ane's standing instruction: from now on, verified hyperlinks + recency check apply system-wide to MEL/SRHR output, not on-request.

**Architectural note:** This rule is anchored in three layers — (1) `~/.claude/CLAUDE.md` Citation Standards as the constitutional source, (2) this skill file as immediate operational guidance, (3) `ann-overlay.md`, `vi-overlay.md`, `researcher-overlay.md` as repo-controlled patches that survive any upstream skill restore. The three-layer architecture prevents skill-restore overwrites from silently dropping the rule.

---

## [2026-04-26] — Researcher model default

**Skills affected:** researcher

### Researcher
- **Model default**: added `model: opus` to frontmatter — Researcher now always runs on Opus regardless of invocation path (Ann-spawned or direct)
- **Session Start model check**: added self-check that notifies Ane if invoked on a non-Opus model

---

## [2026-04-26] — Agent system audit improvements

**Skills affected:** ann, vi, li, researcher
**System-level additions:** `mel_wiki/wiki/domain-standards.md`, `CHANGELOG.md`

### Ann
- **Vi failure path**: added explicit halt-and-present protocol when Vi fails both return cycles in PHASE 5
- **SIMPLE task insight capture**: added lightweight wiki flag step in PHASE 6 for SIMPLE tasks that do not generate an Evidence Brief
- **Cost estimate model**: replaced vague "rough range" with defined token-range bands
- **Domain standards reference**: added link to `mel_wiki/wiki/domain-standards.md` as primary source; inline block retained as quick reference

### Vi
- **Progress signal clarification**: marked as informational; execution continues immediately without waiting for response
- **Post-escalation compile logic**: escalated subtasks are explicitly excluded from the coverage check and placed in the ESCALATION annex
- **Contradiction resolution**: added protocol for when specialists contradict on material points (flag, state precedence, mark for verification)
- **Standing instructions**: added optional block allowing Ann to pass Ane's validated preferences to Vi's specialist design
- **Domain standards reference**: added link to `mel_wiki/wiki/domain-standards.md`

### Li
- **CATALOG table schema**: defined explicit column headers (`Title | Author(s) | Year | Language | Doc_type | Key_topics | Quality | Readable`)
- **First-run setup**: added artifact-log.md creation check in INGEST-FROM-RESEARCHER Step 2
- **LINT trigger**: clarified as "on request or automatically as part of CURATE (weekly)" — removes ambiguous standalone "weekly" claim

### Researcher
- **Tool unavailability fallback**: added protocol for Consensus / PubMed / knowledge MCP failure — log and continue, do not block
- **Roster advisory language**: clarified that specialist roster in Artifact A is advisory; Vi owns final design
- **Evidence Brief length cap**: Artifact A limited to 2,500 words; prioritisation order defined
- **Intra-evidence conflict resolution**: added explicit conflict flagging protocol for contradictory Tier 1 sources
- **Domain standards reference**: added link to `mel_wiki/wiki/domain-standards.md`

### System-level
- Created `mel_wiki/wiki/domain-standards.md` — single source of truth for current authoritative framework versions; replaces four identical embedded blocks
- Created `CHANGELOG.md` — documents all skill changes for future reference

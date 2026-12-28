# Optional follow-ups: the steps for each loop

Read by `/wrap-up` Phase 5 after Ane accepts a loop. The triggers and standing rules stay in `SKILL.md`. Moved word for word from `SKILL.md` on 2026-12-25.

### Loop 1 — Skill-improvement capture (inline fix, this session)

Captures a **single-session, generalizable improvement to a skill that was actually used this session**: a gotcha that will recur, a missing step that caused rework, or a newly-proven capability the skill does not yet document.

**On accept, per confirmed skill:**
1. Edit the skill's **repo clone**, never the live `~/.claude/skills/<name>` junction (the SessionStart `npx skills add` overwrites the junction from the repo). For Ane's skills the clone is `~/OneDrive/GitHub/personal-skills/skills/<name>/SKILL.md`; a third-party skill lives in its own repo.
2. Apply `edit-preservation`: scope-bounded, add rather than rewrite, every line outside the change byte-identical.
3. Commit + push that repo (single-quoted heredoc message, conventional prefix, `Co-Authored-By` footer per CLAUDE.md).
4. **Sync the work-folder mirror** when one exists at `.claude/skills/<name>/SKILL.md`: copy the new content over it and commit it in the work-folder repo, so web sessions are not left stale.
5. **Going live.** No lock-regen and no in-repo install, for any skill, core or not (rewritten 2026-10-13: the `.agents/skills` stores are retired and the harness no longer reads them, work-folder commit 432f2d82). `check_skill_repo_chain` now compares the live `~/.claude/skills/<name>/SKILL.md` to the clone for every first-party skill; once step 3 has committed and pushed the clone, a lagging live copy reports as a pass with a self-heal note, and the next SessionStart refresh makes it live. Refresh in-session only when you will re-invoke the edited skill later in the same session: `npx -y skills add gasserane/personal-skills --global --agent claude-code -y` (the SessionStart hook's own command). NEVER `--all` — it installs to every known agent and recreates the retired `.agents/skills` stores. NEVER a project-mode install from the repo root — checked 2026-10-13: `--agent claude-code` without `--global` writes `.claude/skills/` copies plus a `skills-lock.json` into the current directory, dirtying the clone.
6. The change goes live on the **next session start** (the `--global` install pulls the repo). Say so.

**Confirm.** If any skill was updated, append to the report:
```
SKILL IMPROVEMENTS
  ✅ <skill> — <one-line change> (committed <sha>, live next session)
```

### Loop 2 — Skill-fit scan (should a skill have done this work?)

Looks at the *type of work* the session contained, classifies it into one of three outcomes, and hands Ane the matching follow-up. It writes nothing except an opt-in backlog line.

**What to produce.**
- For **NEW** and **ENHANCE**, produce all of:
  1. **Signal** in one line: `[NEW: <proposed-skill-name> | ENHANCE: <existing-skill>] — <the recurring work> — <why a skill or the improvement beats doing it by hand>`. For ENHANCE, also state the precise gap: what the skill does now, what it failed to do this session, and what "perfect fit" would look like.
  2. **Plan** in 3 to 6 steps: scope and trigger phrases (NEW) or the exact change and where it lands in the skill file (ENHANCE); which existing skills or agents it composes with or sits beside, named, to prove it is not a duplicate; the build route (`skill-creator` for a focused skill or change, or `superpowers:brainstorming` → `writing-plans` → `writing-skills` for a larger build); the clone path `~/OneDrive/GitHub/personal-skills/skills/<name>/`; and the close-out (run `/test`, commit and push the clone, sync the work-folder mirror at `.claude/skills/<name>/`, live next session).
  3. **Start prompt** — a fenced, self-contained prompt Ane can paste into a fresh session. It names the skill and its one job (NEW) or its one improvement (ENHANCE), states the build skill to invoke first, gives the clone path, states explicitly how it differs from the nearest existing skill so the new session does not rebuild or duplicate, and ends with "run /test, then commit and push both surfaces".

**Optional stash (NEW and ENHANCE only).** This is the one write in Loop 2, and it lands *after* the Phase 4 commit, so it must commit itself rather than be left orphaned. Offer once, default no: `Save this to the skill-ideas backlog? (y/n)`. On yes: append the signal, plan, and start prompt to `agent-improvements/skill-ideas-backlog.md` (apply `edit-preservation`; create with an `# Skill ideas backlog` heading if absent), then stage, commit, and push that one file in the work-folder repo. Do not leave it uncommitted.

**Confirm.** Append only the line(s) that apply to the report:
```
SKILL OPPORTUNITY
  💡 ALREADY COVERED: /<skill> does this — trigger "<phrase>"; use it next time
  💡 NEW <proposed-name>: <one-line opportunity> — plan + start prompt below
  💡 ENHANCE <skill>: <gap in one line> — improvement + plan + start prompt below
```
For NEW and ENHANCE, print the plan and start prompt under the report.

### Loop 3 — Post-deliverable learning capture (human learning, runs last)

Feeds *Ane*, not the system. Runs last because the vault may be unreachable and it is the least critical loop; a skip or an unreachable vault must never affect the safety-critical commit, which already completed in Phase 4.

**On accept.** Run the `journal-reflection` **Post-deliverable capture** mode (the three questions: what it taught you about the work; what you would do differently; one thing to carry forward) and append the answers to `5 JURNAL/Learning/deliverable-learning-log.md` per that skill's File-placement rule (running log, edit-preservation, create with frontmatter if absent). Do not auto-answer the prompts; her words go in verbatim.

**Confirm.** If a capture was written, append to the report:
```
LEARNING CAPTURE
  ✅ Appended to 5 JURNAL/Learning/deliverable-learning-log.md
```

### Loop 4 — Token-cost actual capture (closes the calibration gap)

Graduates this session's `cost-calibration-log.md` row from an estimate to a firm actual. The agent cannot read its own token count (Claude Code does not expose per-run counts to the agent), so an Ane paste is the only capture path, and it must run before the terminal closes or the row graduates to `not observed` after 14 days.

**Where rows go.** The log's table is deliberately its LAST section (restructured 2026-08-05): append new rows at the end of the file and they land inside the table by construction. Do not insert rows above the narrative sections.

**A row dated today is not necessarily THIS session's row.** Ane runs parallel sessions and each wraps up independently, so a same-day row may belong to a different slice of work entirely. Before updating any row, read its Notes cell and confirm it describes what this session actually did. On 2026-07-31 a parallel session appended a row for a short tail session, whose own note says it covers only the post-`/clear` tail; overwriting it with this session's much larger figure would have destroyed one real measurement and mis-stated another. **The test is the slice, not the date.** Same slice: update in place. Different slice: append a new row, and note in both Notes cells that they are siblings from concurrent sessions. When you cannot tell which, ask Ane rather than guess — the factual-reliability rule covers cost figures too.

**Notes cell (added 2026-11-27, Run 9 item 9).** The Notes cell carries numbered calibration signals: what went wrong, what was misdiagnosed, what was fixed at source, one numbered clause each. A row with a cost figure and no signals is a cost record, not a calibration row. Evidence: rows before 2026-10-14 carried signals in 38% of cases, rows after in 3%, because no surface asked for them.

**The row itself (added 2026-12-28, Run 10 item 1).** Written on every wrap-up of a session that produced or changed a file for Ane, without asking. Append one line at the end of the file with the table's eight columns: Date, Task slug, Complexity (`direct` when no orchestration ran), Specialists / approach, Estimated band (`not estimated` when none was given), Actual (`cost not asked`, or `[pending — Ane: paste from terminal]` when the paste is due), Variance (`n/a`), Notes. Notes holds one to three numbered signals, or `no correction`. Signals describe how the work went, never the content of the deliverable: no personal data, no journal content, no service-seeker identifiers. Stage and commit this one file, with the Phase 6 handoff when there is one.

**On accept.** Ask Ane to paste the `/cost` block (context tokens used, `$` cost, cache %, duration). Then:
1. Identify the cost-calibration row(s) this session opened, matched by task slug and today's date. A row that already holds a firm actual from an earlier wrap-up in the same session is updated, not duplicated.
2. **One row:** write the pasted figure to that row's `Actual`, then compute `Variance` against its `Estimated band` (flag `⚠️ over-band` at actual ≥ 1.5× the upper bound). Update the row in place with Edit (apply `edit-preservation`; touch only that row).
3. **More than one row:** the `/cost` total is the session sum, not per-task. Ask Ane for the rough split. If she gives one, write each row. If not, record the total against the largest-scope row, annotate the others `[shared session total — see <slug>]`, and never write a fabricated per-row figure (factual-reliability rule).
4. Refresh the log's variance-summary counts if the file maintains them (total rows, firm-observed count, over-band count).
5. Stage, commit, and push this one file in the work-folder repo. It lands after the Phase 4 commit, so it commits itself (single-quoted heredoc message, conventional prefix, `Co-Authored-By` footer per CLAUDE.md).

**Attribution note (measured 2026-08-04).** The `/cost` panel RESETS across `/clear` (observed in one terminal: the next thread's total started again from zero after `/clear`). A pasted figure therefore covers the current thread only, back to the last `/clear` or terminal start.

**Confirm.** If an actual was written, append to the report:
```
COST ACTUAL
  ✅ <task-slug> — actual <Nk> vs est <band> (<variance>); committed <sha>
```

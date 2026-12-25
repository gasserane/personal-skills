# Git recovery notes

Read by `/wrap-up` Phase 4. Moved word for word from `SKILL.md` on 2026-12-25.

## Branch integrity: why SUSPICIOUS is not a verdict

Two of its three symptoms fire just as readily on a second Claude Code session committing the repo's own work, and on a repo that commits to `main` by design, which this one does.

Evidence (2026-07-31): commit `29d2a31` landed on `main` mid-wrap-up, unauthored by the session; it held exactly the six files sitting uncommitted moments earlier, so it was a parallel session, and `reset --hard` would have destroyed an evening of real work that was never at risk.

## When a push hangs, times out or fails on credentials

If push hangs (times out) or fails with a credential/authentication prompt error — Git Credential Manager cannot prompt in a Claude Code session — retry through the GitHub CLI's stored token — but **reset the helper chain first**: `git -c "credential.helper=" -c "credential.helper=!gh auth git-credential" push`. The empty `credential.helper=` is load-bearing. `-c` APPENDS to the inherited chain rather than replacing it, so the plain `git -c "credential.helper=!gh auth git-credential" push` form leaves Git Credential Manager first in line and hangs on GCM exactly as the unmodified push did (observed twice, 2026-07-27, each hanging past a 2-3 min timeout; the reset form then pushed in seconds). Confirm the token exists before blaming the network: `gh auth status` should show a `gho_` token carrying the `repo` scope. Diagnose fast rather than waiting on a timeout: `GIT_TERMINAL_PROMPT=0 git -c credential.interactive=never push` fails immediately with "cannot prompt" when credentials are the cause. A timed-out push never loses the commit; check `git log "@{u}.."` before re-committing (see the `reference_git_push_credential_hang` memory, 2026-07-16). **Before any retry after a timeout, kill the stale `git.exe` processes the timed-out attempt left behind** — they hold the connection/lock and block every retry until cleared (proven 3x on 2026-07-16/17): `for pid in $(tasklist //FI "IMAGENAME eq git.exe" //FO CSV | tail -n +2 | cut -d',' -f2 | tr -d '"'); do taskkill //PID $pid //F; done`, then push again.

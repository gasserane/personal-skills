"""claude.ai account sync on disk (spec § 2), in two layouts:

- ~/.claude/plugins/synced/<org-id>_<account-id>/<name>[~g<N>]/skills/<name>/ holds uploaded skills.
  A re-upload lands in a new ~g<N> folder and the old folder can stay beside it, so the account's
  manifest.json ("generation") decides which one is live.
- ~/.claude/skills/synced/<org-id>_<account-id>/<name>/ is the older layout. Built-in skills still use it.
"""
from __future__ import annotations

import json
import re
from dataclasses import dataclass, field
from datetime import datetime, timedelta, timezone
from pathlib import Path

from .gitops import git, last_publish
from .paths import PORTABLE_FOLDERS, Env, all_skill_dirs, resolve, tier_of


def active_account_name(env: Env) -> str | None:
    """<org-id>_<account-id> of the account Claude Code is signed in to (~/.claude.json oauthAccount).

    Other folders under synced/ belong to accounts used earlier. Claude Code does not
    load them: on 2026-10-08 the session listed the active account's mel-discipline-2
    and not the old account's mel-discipline.
    """
    try:
        data = json.loads(env.claude_json.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return None
    acct = data.get("oauthAccount") or {}
    org, user = acct.get("organizationUuid"), acct.get("accountUuid")
    return f"{org}_{user}" if org and user else None


def active_account_dir(env: Env) -> Path | None:
    name = active_account_name(env)
    if not name:
        return None
    for root in (env.plugins_synced_root, env.synced_root):
        if (root / name).is_dir():
            return root / name
    return None


def account_names(env: Env) -> list[str]:
    return sorted({p.name for root in (env.plugins_synced_root, env.synced_root) if root.is_dir()
                   for p in root.iterdir() if p.is_dir() and not p.name.startswith(".")})


def _scan(root: Path) -> list[Path]:
    return sorted(p.parent for p in root.glob("*/SKILL.md")) if root.is_dir() else []


def visible_skill_dirs(env: Env, all_accounts: bool = False) -> list[tuple[str, Path]]:
    """(location, folder) for every skill Claude Code can list: local, project, account."""
    out = [("local", d) for d in _scan(env.claude_skills)]
    out += [("project", d) for d in _scan(env.work_folder / ".claude" / "skills")]
    active = active_account_name(env)
    for acct in account_names(env):
        if all_accounts or acct == active:
            label = f"account:{acct[:8]}" + ("" if acct == active else " (inactive)")
            out += [(label, c.folder) for _, c in sorted(account_copies(env, acct).items())]
    return out


VARIANT_RE = re.compile(r"^(?P<base>.+)-(?P<n>\d+)$")
NAME_LINE_RE = re.compile(r"^name:[ \t]*[\"']?([a-z0-9-]+)[\"']?[ \t]*$", re.M)


def _manifest_entries(account_dir: Path, key: str) -> list[dict] | None:
    """The manifest's list under key, or None when the file is absent or unreadable."""
    try:
        return json.loads((account_dir / "manifest.json").read_text(encoding="utf-8")).get(key, [])
    except (OSError, ValueError):
        return None


@dataclass
class AccountCopy:
    folder: Path
    updated: str = ""


GENERATION_RE = re.compile(r"^(?P<base>.+?)(?:~g(?P<n>\d+))?$")


def _plugin_copies(root: Path) -> dict[str, AccountCopy]:
    if not root.is_dir():
        return {}
    on_disk: dict[str, dict[int, Path]] = {}
    for d in root.iterdir():
        if d.is_dir() and not d.name.startswith("."):
            m = GENERATION_RE.match(d.name)
            on_disk.setdefault(m["base"], {})[int(m["n"] or 1)] = d
    entries = _manifest_entries(root, "plugins")
    if entries is None:  # no manifest: trust the newest folder of each name
        entries = [{"name": n} for n in on_disk]
    out: dict[str, AccountCopy] = {}
    for e in entries:  # a folder the manifest does not list was deleted on claude.ai
        gens = on_disk.get(e.get("name", ""))
        if not gens:
            continue
        folder = gens.get(e.get("generation") or 1) or gens[max(gens)]
        for skill in _scan(folder / "skills"):
            out[skill.name] = AccountCopy(skill, e.get("updatedAt", ""))
    return out


def account_copies(env: Env, account: str) -> dict[str, AccountCopy]:
    """Every live skill of one account by name. The plugin layout wins over the older one."""
    old = env.synced_root / account
    times = {s.get("name", ""): s.get("updatedAt", "") for s in _manifest_entries(old, "skills") or []}
    out = {d.name: AccountCopy(d, times.get(d.name, "")) for d in _scan(old)}
    out.update(_plugin_copies(env.plugins_synced_root / account))
    return out


def normalise(text: str) -> str:
    """Ignore line endings, trailing newlines, and claude.ai quoting the name line."""
    text = text.replace("\r\n", "\n").rstrip("\n")
    return NAME_LINE_RE.sub(lambda m: f"name: {m.group(1)}", text, count=1)


@dataclass
class VerifyRow:
    account: str
    active: bool
    status: str
    variants: list[str] = field(default_factory=list)

    def __str__(self) -> str:
        extra = f"  duplicate variants: {', '.join(self.variants)}" if self.variants else ""
        return f"{self.account} ({'active' if self.active else 'inactive'}): {self.status}{extra}"


def _parse_time(value: str) -> datetime | None:
    try:
        t = datetime.fromisoformat(value.replace("Z", "+00:00"))
    except ValueError:
        return None
    return t if t.tzinfo else t.replace(tzinfo=timezone.utc)  # no offset: treat as UTC


NEWER = "newer on claude.ai"


def verify_account(source_text: str, name: str, account: str, copies: dict[str, AccountCopy], active: bool,
                   published_at: datetime | None, source_at: datetime | None) -> VerifyRow:
    variants = sorted(n for n in copies if (m := VARIANT_RE.match(n)) and m["base"] == name)
    copy = copies.get(name)
    if copy is None:
        return VerifyRow(account[:8], active, "missing", variants)
    if normalise((copy.folder / "SKILL.md").read_text(encoding="utf-8")) == normalise(source_text):
        return VerifyRow(account[:8], active, "match", variants)
    synced_at = _parse_time(copy.updated)
    if published_at and synced_at and synced_at < published_at:
        return VerifyRow(account[:8], active, "not-synced-yet", variants)
    if source_at and synced_at and synced_at > source_at:
        return VerifyRow(account[:8], active, NEWER, variants)
    return VerifyRow(account[:8], active, "mismatch", variants)


def verify(env: Env, name: str, all_accounts: bool = False) -> list[VerifyRow]:
    src = resolve(env, name)
    source = (src / "SKILL.md").read_text(encoding="utf-8")
    published = last_publish(env, name)
    published_at = published[1] if published else None
    stamp = git(env, "log", "-1", "--format=%cI", "--", f"{tier_of(src)}/{name}").strip()
    active = active_account_name(env)
    accounts = account_names(env) if all_accounts else [active] if active in account_names(env) else []
    return [verify_account(source, name, acct, account_copies(env, acct), acct == active,
                           published_at, _parse_time(stamp))
            for acct in accounts]


def _same_skill_text(a: Path, b: Path) -> bool:
    try:
        return (normalise((a / "SKILL.md").read_text(encoding="utf-8"))
                == normalise((b / "SKILL.md").read_text(encoding="utf-8")))
    except OSError:
        return False


def dupes(env: Env, all_accounts: bool = False) -> list[str]:
    """Names Claude Code would list twice, including <name> against claude.ai's <name>-2."""
    found: dict[str, list[tuple[str, Path]]] = {}
    for where, d in visible_skill_dirs(env, all_accounts):
        found.setdefault(d.name, []).append((where, d))
    seen: dict[str, list[str]] = {}
    differs: set[str] = set()
    for n, entries in found.items():
        where = [w for w, _ in entries]
        if "local" in where and "project" in where:
            local = next(d for w, d in entries if w == "local")
            project = next(d for w, d in entries if w == "project")
            if _same_skill_text(local, project):
                entries = [e for e in entries if e[0] != "project"]  # a mirror, not a second skill
            else:
                differs.add(n)
        seen[n] = [w for w, _ in entries]
    lines = []
    for n, w in sorted(seen.items()):
        if len(w) > 1:
            lines.append(f"{n}: {', '.join(w)}" + (" (project copy differs)" if n in differs else ""))
    for n in sorted(seen):
        m = VARIANT_RE.match(n)
        if m and m["base"] in seen:
            lines.append(f"{n} next to {m['base']}: claude.ai renamed a same-name upload")
    return lines


def freshness_message(env: Env, now: datetime | None = None) -> str | None:
    """SessionStart warning when an org/ or account/ source differs from its synced copy."""
    names = [d.name for d in all_skill_dirs(env, PORTABLE_FOLDERS)]
    if not names:
        return None
    if active_account_dir(env) is None:
        return ("⚠️ Upload-freshness check: no synced folder for the signed-in claude.ai account "
                "under ~/.claude/plugins/synced or ~/.claude/skills/synced, so org/ and account/ skills cannot be checked.")
    now = now or datetime.now(timezone.utc)
    stale, newer = [], []
    for n in names:
        try:
            row = verify(env, n)[0]
            if row.status == "match":
                continue
            published = last_publish(env, n)
            if published and now - published[1] < timedelta(hours=1):
                continue  # account sync runs about every 10 minutes (fact 2)
        except Exception:
            continue  # an unreadable or ambiguous skill must not break the session-start check
        if row.status == NEWER:
            newer.append(n)
        else:
            stale.append(f"{n} ({row.status})")
    parts = []
    if newer:
        parts.append("Newer on claude.ai than in personal-skills: " + ", ".join(newer)
                     + ". Do NOT upload or delete these: copy the claude.ai text into the repo first.")
    if stale:
        parts.append("claude.ai copies differ from personal-skills: " + ", ".join(stale)
                     + ". Compare the two texts first; if the repo is the right one, upload dist/<name>.zip "
                       "(delete the old copy first), then run: python tools/publish.py verify <name>")
    return "⚠️ " + " ".join(parts) if parts else None

from __future__ import annotations

import re
import subprocess
from pathlib import Path
from typing import Any

from radar.config import RadarConfig

MAX_CONTENT_FILE_BYTES = 256 * 1024
MAX_STATE_FILE_BYTES = 8 * 1024 * 1024

ALLOWED_EXACT_FILES = frozenset(
    {
        ".gitattributes",
        ".gitignore",
        ".githooks/pre-commit",
        "README.md",
        "AGENTS.md",
        "BOT_SETUP.md",
        "pyproject.toml",
        "state/registry.jsonl",
        "state/cursors.json",
        "config/projects.toml",
        "config/sources.toml",
        "config/taxonomy.toml",
        "config/decisions.schema.json",
        "config/local.example.toml",
    }
)
ALLOWED_PREFIXES = (
    "digests/",
    "weekly/",
    "items/",
    "indexes/",
    "radar/",
    "tests/",
)

SECRET_PATTERNS: list[tuple[str, re.Pattern[str]]] = [
    ("github_classic_token", re.compile(r"\bgh[pousr]_[A-Za-z0-9]{20,}\b")),
    ("github_fine_grained_token", re.compile(r"\bgithub_pat_[A-Za-z0-9_]{20,}\b")),
    ("openai_or_api_key", re.compile(r"\bsk-[A-Za-z0-9\-_]{20,}\b")),
    ("aws_access_key", re.compile(r"\bAKIA[0-9A-Z]{16}\b")),
    ("private_key_block", re.compile(r"-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----")),
    ("bearer_token", re.compile(r"\bBearer\s+[A-Za-z0-9._\-]{24,}\b")),
]

LOCAL_PATH_PATTERNS: list[tuple[str, re.Pattern[str]]] = [
    ("windows_abs_path", re.compile(r"(?i)\b[A-Z]:\\{1,2}(?:Users|Projects|Work|Documents|Desktop)\\{1,2}[^\s\"'`]+")),
    ("windows_slash_path", re.compile(r"(?i)\b[A-Z]:/(?:Users|Projects|Work|Documents|Desktop)/[^\s\"'`]+")),
    ("macos_home_path", re.compile(r"(?<![A-Za-z0-9_])/Users/[A-Za-z0-9._\-]+/[^\s\"'`]+")),
    ("file_uri", re.compile(r"file:///[A-Za-z]:/[^\s\"'`]+")),
]

# Guard source itself contains pattern definitions; skip regex self-match on radar/guard.py and tests/
SKIP_CONTENT_SCAN_PATHS = frozenset({"radar/guard.py"})


def _norm_rel(rel_posix: str) -> str:
    norm = rel_posix.replace("\\", "/")
    while norm.startswith("./"):
        norm = norm[2:]
    return norm


def is_whitelisted_path(rel_posix: str) -> bool:
    norm = _norm_rel(rel_posix)
    if norm in ALLOWED_EXACT_FILES:
        return True
    return any(norm.startswith(prefix) for prefix in ALLOWED_PREFIXES)


def scan_text(text: str, label: str, cfg: RadarConfig) -> list[str]:
    """Scan an in-memory text payload for secrets, local paths, and configured deny_terms."""
    violations: list[str] = []
    for name, pat in SECRET_PATTERNS:
        if pat.search(text):
            violations.append(f"[SECRET:{name}] detected in {label}")
    for name, pat in LOCAL_PATH_PATTERNS:
        if pat.search(text):
            violations.append(f"[LOCAL_PATH:{name}] detected in {label}")
    low = text.lower()
    for term in cfg.deny_terms:
        if term and term.lower() in low:
            violations.append(f"[DENY_TERM] configured private term matched in {label}")
    return violations


def scan_paths(
    repo_root: Path,
    rel_paths: list[str],
    cfg: RadarConfig,
    *,
    apply_only_paths: bool = False,
) -> list[str]:
    """Scan candidate paths for whitelist, size, secrets, local paths, and deny_terms."""
    violations: list[str] = []
    deny_terms = [t.lower() for t in cfg.deny_terms]
    apply_prefixes = ("digests/", "weekly/", "items/", "indexes/")
    apply_exact = {"README.md", "state/registry.jsonl", "state/cursors.json"}

    for raw_rel in rel_paths:
        rel = _norm_rel(raw_rel)
        if not is_whitelisted_path(rel):
            violations.append(f"[PATH_BLOCKED] {rel} is outside the public-repo whitelist")
            continue
        if apply_only_paths and rel not in apply_exact and not rel.startswith(apply_prefixes):
            violations.append(f"[APPLY_PATH_BLOCKED] {rel} is outside automated apply output paths")
            continue

        full = repo_root / rel
        if not full.exists() or not full.is_file():
            continue

        size = full.stat().st_size
        limit = MAX_STATE_FILE_BYTES if rel == "state/registry.jsonl" else MAX_CONTENT_FILE_BYTES
        if size > limit:
            violations.append(f"[SIZE_LIMIT] {rel} is {size} bytes (max {limit})")
            continue

        if rel in SKIP_CONTENT_SCAN_PATHS or rel.startswith("tests/"):
            continue

        try:
            text = full.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            violations.append(f"[BINARY_BLOCKED] {rel} is not valid UTF-8 text")
            continue

        for name, pat in SECRET_PATTERNS:
            if pat.search(text):
                violations.append(f"[SECRET:{name}] detected in {rel}")
        for name, pat in LOCAL_PATH_PATTERNS:
            if pat.search(text):
                violations.append(f"[LOCAL_PATH:{name}] detected in {rel}")
        low = text.lower()
        for term in deny_terms:
            if term and term in low:
                violations.append(f"[DENY_TERM] configured private term matched in {rel}")
    return violations


def run_git(repo_root: Path, args: list[str], *, check: bool = True) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        ["git", *args],
        cwd=str(repo_root),
        text=True,
        encoding="utf-8",
        errors="replace",
        capture_output=True,
        check=check,
    )


def get_staged_files(repo_root: Path) -> list[str]:
    proc = run_git(repo_root, ["diff", "--cached", "--name-only", "--diff-filter=ACMR"], check=True)
    return [line.strip() for line in proc.stdout.splitlines() if line.strip()]


def get_tracked_and_untracked_files(repo_root: Path) -> list[str]:
    proc = run_git(repo_root, ["status", "--porcelain", "-uall"], check=True)
    out: list[str] = []
    for line in proc.stdout.splitlines():
        if not line.strip():
            continue
        path_part = line[3:].strip()
        if " -> " in path_part:
            path_part = path_part.split(" -> ", 1)[1].strip()
        out.append(path_part.strip('"'))
    return out


def commit_and_push_apply(
    repo_root: Path,
    changed_paths: list[str],
    commit_message: str,
    cfg: RadarConfig,
    *,
    push: bool = False,
) -> dict[str, Any]:
    """Verify guardrails, commit strictly whitelisted apply files, and idempotently push."""
    unique_paths = sorted(set(p.replace("\\", "/") for p in changed_paths))
    violations = scan_paths(repo_root, unique_paths, cfg, apply_only_paths=True)
    if violations:
        raise RuntimeError("Guardrail blocked apply commit:\n" + "\n".join(violations))

    if unique_paths:
        run_git(repo_root, ["add", "--", *unique_paths], check=True)

    staged = get_staged_files(repo_root)
    staged_violations = scan_paths(repo_root, staged, cfg, apply_only_paths=True)
    if staged_violations:
        run_git(repo_root, ["reset", "HEAD"], check=False)
        raise RuntimeError("Guardrail blocked staged files:\n" + "\n".join(staged_violations))

    committed_sha: str | None = None
    if staged:
        run_git(repo_root, ["commit", "-m", commit_message], check=True)
        committed_sha = run_git(repo_root, ["rev-parse", "HEAD"], check=True).stdout.strip()
    else:
        head_proc = run_git(repo_root, ["rev-parse", "HEAD"], check=False)
        if head_proc.returncode == 0:
            committed_sha = head_proc.stdout.strip()

    pushed = False
    push_note = "push skipped"
    if push:
        remote_proc = run_git(repo_root, ["remote", "get-url", "origin"], check=False)
        if remote_proc.returncode != 0 or not remote_proc.stdout.strip():
            push_note = "no origin remote configured; local commit preserved"
        else:
            branch = run_git(repo_root, ["rev-parse", "--abbrev-ref", "HEAD"], check=True).stdout.strip()
            # Check if remote already has HEAD (idempotent retry after post-push crash)
            ls_remote = run_git(repo_root, ["ls-remote", "origin", f"refs/heads/{branch}"], check=False)
            remote_sha = ls_remote.stdout.split()[0] if ls_remote.returncode == 0 and ls_remote.stdout.strip() else None
            if committed_sha and remote_sha == committed_sha:
                pushed = True
                push_note = f"already up to date on origin/{branch} ({committed_sha[:8]})"
            else:
                push_proc = run_git(repo_root, ["push", "-u", "origin", branch], check=False)
                if push_proc.returncode == 0:
                    pushed = True
                    push_note = f"pushed to origin/{branch}"
                else:
                    push_note = f"push failed (local commit preserved for next retry): {push_proc.stderr.strip()[:200]}"

    return {
        "committed_sha": committed_sha,
        "staged_count": len(staged),
        "pushed": pushed,
        "push_note": push_note,
    }

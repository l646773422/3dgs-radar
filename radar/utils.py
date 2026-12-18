from __future__ import annotations

import hashlib
import json
import os
import re
import time
from contextlib import contextmanager
from datetime import datetime, timedelta, timezone
from pathlib import Path
from typing import Any, Iterator
from urllib.parse import parse_qsl, urlencode, urlsplit, urlunsplit
from zoneinfo import ZoneInfo, ZoneInfoNotFoundError

WINDOWS_RESERVED_NAMES = frozenset(
    {
        "con",
        "prn",
        "aux",
        "nul",
        *(f"com{i}" for i in range(1, 10)),
        *(f"lpt{i}" for i in range(1, 10)),
    }
)

TRACKING_QUERY_PREFIXES = ("utm_", "fbclid", "gclid", "mc_cid", "mc_eid", "ref", "ref_src", "s")

ARXIV_URL_RE = re.compile(
    r"https?://(?:www\.)?(?:export\.)?arxiv\.org/(?:abs|pdf|html|src)/([0-9]{4}\.[0-9]{4,5}|[a-z\-]+(?:\.[A-Z]{2})?/[0-9]{7})(?:v(\d+))?(?:\.pdf)?",
    re.IGNORECASE,
)
ARXIV_BARE_ID_RE = re.compile(r"^([0-9]{4}\.[0-9]{4,5}|[a-z\-]+(?:\.[A-Z]{2})?/[0-9]{7})(?:v(\d+))?$", re.IGNORECASE)
ARXIV_DOI_RE = re.compile(r"^10\.48550/arxiv\.([0-9]{4}\.[0-9]{4,5})(?:v(\d+))?$", re.IGNORECASE)
GITHUB_REPO_URL_RE = re.compile(
    r"https?://(?:www\.)?github\.com/([A-Za-z0-9_.\-]+)/([A-Za-z0-9_.\-]+?)(?:\.git)?(?:/(?:tree|blob|releases|issues|pull)/.*|/?$)",
    re.IGNORECASE,
)


def get_tz(tz_name: str = "Asia/Shanghai") -> timezone | ZoneInfo:
    try:
        return ZoneInfo(tz_name)
    except ZoneInfoNotFoundError:
        if tz_name == "Asia/Shanghai":
            return timezone(timedelta(hours=8))
        return timezone.utc


def utc_now() -> datetime:
    return datetime.now(timezone.utc)


def iso_utc(dt: datetime | None = None) -> str:
    dt = dt or utc_now()
    if dt.tzinfo is None:
        dt = dt.replace(tzinfo=timezone.utc)
    return dt.astimezone(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def parse_iso_utc(raw: str | None) -> datetime | None:
    if not raw:
        return None
    text = raw.strip()
    if text.endswith("Z"):
        text = text[:-1] + "+00:00"
    try:
        dt = datetime.fromisoformat(text)
    except ValueError:
        return None
    if dt.tzinfo is None:
        dt = dt.replace(tzinfo=timezone.utc)
    return dt.astimezone(timezone.utc)


def business_date(now: datetime | None = None, tz_name: str = "Asia/Shanghai") -> str:
    dt = (now or utc_now()).astimezone(get_tz(tz_name))
    return dt.strftime("%Y-%m-%d")


def iso_week_label(date_str: str) -> str:
    dt = datetime.strptime(date_str, "%Y-%m-%d")
    iso_year, iso_week, _ = dt.isocalendar()
    return f"{iso_year}-W{iso_week:02d}"


def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def sha256_text(text: str) -> str:
    return sha256_bytes(text.encode("utf-8"))


def sha256_file(path: Path) -> str:
    return sha256_bytes(path.read_bytes())


def atomic_write_text(path: Path, content: str, *, retries: int = 8) -> None:
    """Windows-safe atomic UTF-8 LF write using temp file + os.replace with retry."""
    path.parent.mkdir(parents=True, exist_ok=True)
    normalized = content.replace("\r\n", "\n").replace("\r", "\n")
    tmp = path.parent / f".{path.name}.{os.getpid()}.{time.time_ns()}.tmp"
    try:
        with open(tmp, "w", encoding="utf-8", newline="\n") as fh:
            fh.write(normalized)
            fh.flush()
            os.fsync(fh.fileno())
        last_err: OSError | None = None
        for attempt in range(retries):
            try:
                os.replace(tmp, path)
                return
            except PermissionError as exc:
                last_err = exc
                time.sleep(0.05 * (attempt + 1))
        if last_err is not None:
            raise last_err
    finally:
        if tmp.exists():
            try:
                tmp.unlink()
            except OSError:
                pass


def atomic_write_json(path: Path, obj: Any) -> None:
    text = json.dumps(obj, ensure_ascii=False, indent=2, sort_keys=True) + "\n"
    atomic_write_text(path, text)


def write_if_changed(path: Path, content: str) -> bool:
    normalized = content.replace("\r\n", "\n").replace("\r", "\n")
    if path.exists():
        try:
            existing = path.read_text(encoding="utf-8").replace("\r\n", "\n")
            if existing == normalized:
                return False
        except OSError:
            pass
    atomic_write_text(path, normalized)
    return True


def safe_slug(text: str, max_len: int = 60) -> str:
    """Produce a stable, Windows-safe lowercase ASCII slug."""
    cleaned = text.lower().strip()
    cleaned = re.sub(r"[^a-z0-9]+", "-", cleaned).strip("-")
    if not cleaned:
        cleaned = "item-" + sha256_text(text)[:8]
    if len(cleaned) > max_len:
        cleaned = cleaned[:max_len].rstrip("-")
    if cleaned in WINDOWS_RESERVED_NAMES:
        cleaned = f"{cleaned}-item"
    return cleaned


def extract_arxiv_id(value: str) -> tuple[str, int | None] | None:
    if not value:
        return None
    val = value.strip()
    m = ARXIV_URL_RE.search(val)
    if m:
        return m.group(1).lower(), int(m.group(2)) if m.group(2) else None
    m2 = ARXIV_DOI_RE.match(val)
    if m2:
        return m2.group(1).lower(), int(m2.group(2)) if m2.group(2) else None
    if val.lower().startswith("arxiv:"):
        val = val[6:].strip()
    m3 = ARXIV_BARE_ID_RE.match(val)
    if m3:
        return m3.group(1).lower(), int(m3.group(2)) if m3.group(2) else None
    return None


def extract_github_repo(url: str) -> str | None:
    if not url:
        return None
    m = GITHUB_REPO_URL_RE.match(url.strip())
    if not m:
        return None
    owner, repo = m.group(1), m.group(2)
    if owner.lower() in {"topics", "search", "orgs", "users", "settings", "notifications", "explore", "marketplace"}:
        return None
    return f"{owner}/{repo}"


def extract_github_urls_from_text(text: str) -> list[str]:
    if not text:
        return []
    found: list[str] = []
    seen: set[str] = set()
    for match in re.finditer(r"https?://(?:www\.)?github\.com/([A-Za-z0-9_.\-]+)/([A-Za-z0-9_.\-]+)", text):
        owner, repo = match.group(1), match.group(2).rstrip(".,);:]'\"")
        if repo.endswith(".git"):
            repo = repo[:-4]
        if owner.lower() in {"topics", "search", "orgs", "users", "settings", "explore", "sponsors"}:
            continue
        norm = f"https://github.com/{owner}/{repo}"
        key = norm.lower()
        if key not in seen:
            seen.add(key)
            found.append(norm)
    return found


def canonicalize_url(raw_url: str) -> str:
    url = raw_url.strip()
    if not url:
        return ""
    arx = extract_arxiv_id(url)
    if arx:
        return f"https://arxiv.org/abs/{arx[0]}"
    parts = urlsplit(url)
    scheme = "https" if parts.scheme in ("http", "https", "") else parts.scheme.lower()
    netloc = parts.netloc.lower()
    if netloc.startswith("www."):
        netloc = netloc[4:]
    path = re.sub(r"/{2,}", "/", parts.path)
    if path != "/" and path.endswith("/"):
        path = path[:-1]
    filtered_q = [
        (k, v)
        for k, v in parse_qsl(parts.query, keep_blank_values=False)
        if not any(k.lower() == p or k.lower().startswith(p) for p in TRACKING_QUERY_PREFIXES)
    ]
    filtered_q.sort()
    query = urlencode(filtered_q)
    return urlunsplit((scheme, netloc, path, query, ""))


def normalize_title(title: str) -> str:
    lowered = title.lower()
    lowered = re.sub(r"[^a-z0-9\u4e00-\u9fff]+", " ", lowered)
    tokens = [tok for tok in lowered.split() if len(tok) > 1 or tok.isdigit()]
    return " ".join(tokens)


def title_similarity(a: str, b: str) -> float:
    na = normalize_title(a)
    nb = normalize_title(b)
    if not na or not nb:
        return 0.0
    if na == nb:
        return 1.0
    ta = set(na.split())
    tb = set(nb.split())
    if not ta or not tb:
        return 0.0
    jaccard = len(ta & tb) / len(ta | tb)
    # Require minimum token overlap to reduce false positives on short template titles like "XXX-GS"
    if len(ta & tb) < 4:
        return min(jaccard, 0.72)
    return jaccard


class LockError(RuntimeError):
    """Raised when another active radar process holds the run lock."""


@contextmanager
def run_lock(lock_path: Path, stale_after_sec: int = 7200) -> Iterator[None]:
    """Exclusive single-writer file lock with stale-lock recovery."""
    lock_path.parent.mkdir(parents=True, exist_ok=True)
    now = time.time()
    if lock_path.exists():
        try:
            data = json.loads(lock_path.read_text(encoding="utf-8"))
            created = float(data.get("created_epoch", 0))
            age = now - created
            if age < stale_after_sec:
                raise LockError(
                    f"Lock {lock_path.name} held by pid={data.get('pid')} "
                    f"(age={int(age)}s < {stale_after_sec}s)"
                )
            lock_path.unlink(missing_ok=True)
        except (ValueError, OSError):
            # Corrupt lock file older than 60s can be cleared
            try:
                mtime = lock_path.stat().st_mtime
                if now - mtime >= 60:
                    lock_path.unlink(missing_ok=True)
                else:
                    raise LockError(f"Unreadable recent lock file: {lock_path.name}")
            except OSError:
                pass

    fd = os.open(str(lock_path), os.O_CREAT | os.O_EXCL | os.O_WRONLY)
    try:
        payload = json.dumps(
            {
                "pid": os.getpid(),
                "created_utc": iso_utc(),
                "created_epoch": now,
            },
            ensure_ascii=False,
        )
        os.write(fd, payload.encode("utf-8"))
    finally:
        os.close(fd)

    try:
        yield
    finally:
        try:
            lock_path.unlink(missing_ok=True)
        except OSError:
            pass

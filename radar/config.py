from __future__ import annotations

import http.client
import json
import os
import time
import tomllib
import urllib.error
import urllib.request
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

RETRYABLE_HTTP_CODES = frozenset({429, 500, 502, 503, 504})


@dataclass
class RadarConfig:
    repo_root: Path
    projects: dict[str, Any]
    taxonomy: dict[str, Any]
    sources: dict[str, Any]
    local: dict[str, Any] = field(default_factory=dict)
    github_token: str | None = None

    @property
    def timezone(self) -> str:
        return str(self.sources.get("general", {}).get("timezone", "Asia/Shanghai"))

    @property
    def http_timeout(self) -> int:
        return int(self.sources.get("general", {}).get("http_timeout_sec", 25))

    @property
    def http_retries(self) -> int:
        return int(self.sources.get("general", {}).get("http_retries", 2))

    @property
    def user_agent(self) -> str:
        return str(self.sources.get("general", {}).get("user_agent", "3dgs-radar/0.1"))

    @property
    def proxies(self) -> dict[str, str]:
        net = self.local.get("network", {}) if isinstance(self.local, dict) else {}
        out: dict[str, str] = {}
        http_p = (net.get("http_proxy") or os.environ.get("HTTP_PROXY") or os.environ.get("http_proxy") or "").strip()
        https_p = (
            net.get("https_proxy") or os.environ.get("HTTPS_PROXY") or os.environ.get("https_proxy") or ""
        ).strip()
        if http_p:
            out["http"] = http_p
        if https_p:
            out["https"] = https_p
        return out

    @property
    def deny_terms(self) -> list[str]:
        priv = self.local.get("privacy", {}) if isinstance(self.local, dict) else {}
        terms = priv.get("deny_terms", [])
        return [str(t).strip() for t in terms if str(t).strip()]


def load_dotenv(path: Path) -> dict[str, str]:
    env: dict[str, str] = {}
    if not path.exists():
        return env
    for raw_line in path.read_text(encoding="utf-8", errors="replace").splitlines():
        line = raw_line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        key, val = line.split("=", 1)
        key = key.strip()
        val = val.strip().strip('"').strip("'")
        if key:
            env[key] = val
    return env


def load_toml(path: Path) -> dict[str, Any]:
    with open(path, "rb") as fh:
        return tomllib.load(fh)


def load_config(repo_root: Path | None = None) -> RadarConfig:
    root = (repo_root or Path.cwd()).resolve()
    cfg_dir = root / "config"
    projects = load_toml(cfg_dir / "projects.toml")
    taxonomy = load_toml(cfg_dir / "taxonomy.toml")
    sources = load_toml(cfg_dir / "sources.toml")
    local_path = cfg_dir / "local.toml"
    local = load_toml(local_path) if local_path.exists() else {}
    dotenv = load_dotenv(root / ".env")
    github_token = (os.environ.get("GITHUB_TOKEN") or dotenv.get("GITHUB_TOKEN") or "").strip() or None
    return RadarConfig(
        repo_root=root,
        projects=projects,
        taxonomy=taxonomy,
        sources=sources,
        local=local,
        github_token=github_token,
    )


class HttpClient:
    """Zero-dependency HTTP client with explicit proxy support, pacing, and retry."""

    def __init__(self, cfg: RadarConfig) -> None:
        self.cfg = cfg
        self._last_request_by_bucket: dict[str, float] = {}
        handlers: list[urllib.request.BaseHandler] = []
        if cfg.proxies:
            handlers.append(urllib.request.ProxyHandler(cfg.proxies))
        self.opener = urllib.request.build_opener(*handlers)

    def _pace(self, bucket: str, min_interval_sec: float) -> None:
        if min_interval_sec <= 0:
            return
        last = self._last_request_by_bucket.get(bucket, 0.0)
        now = time.monotonic()
        wait = min_interval_sec - (now - last)
        if wait > 0:
            time.sleep(wait)
        self._last_request_by_bucket[bucket] = time.monotonic()

    def get_bytes(
        self,
        url: str,
        *,
        headers: dict[str, str] | None = None,
        bucket: str = "default",
        min_interval_sec: float = 0.0,
        retries: int | None = None,
        timeout: int | None = None,
        backoff_base_sec: float = 1.5,
        max_backoff_sec: float = 15.0,
    ) -> tuple[bytes, dict[str, str]]:
        req_headers = {"User-Agent": self.cfg.user_agent}
        if headers:
            req_headers.update(headers)
        max_retries = max(0, self.cfg.http_retries if retries is None else retries)
        last_exc: Exception | None = None
        for attempt in range(max_retries + 1):
            self._pace(bucket, min_interval_sec)
            req = urllib.request.Request(url, headers=req_headers, method="GET")
            try:
                with self.opener.open(req, timeout=timeout or self.cfg.http_timeout) as resp:
                    raw = resp.read()
                    resp_headers = {k.lower(): v for k, v in resp.headers.items()}
                    return raw, resp_headers
            except urllib.error.HTTPError as exc:
                last_exc = exc
                if exc.code in RETRYABLE_HTTP_CODES and attempt < max_retries:
                    retry_after = exc.headers.get("Retry-After") if exc.headers else None
                    delay = backoff_base_sec * (2**attempt)
                    if retry_after:
                        ra_clean = str(retry_after).strip()
                        try:
                            parsed_ra = float(ra_clean)
                            if parsed_ra >= 0:
                                delay = parsed_ra
                        except ValueError:
                            pass
                    try:
                        exc.close()
                    except Exception:
                        pass
                    time.sleep(min(delay, max_backoff_sec))
                    continue
                raise
            except (urllib.error.URLError, TimeoutError, ConnectionResetError, http.client.HTTPException, OSError) as exc:
                last_exc = exc
                if attempt < max_retries:
                    delay = min(backoff_base_sec * (2**attempt), max_backoff_sec)
                    time.sleep(delay)
                    continue
                raise
        assert last_exc is not None
        raise last_exc

    def get_text(
        self,
        url: str,
        *,
        headers: dict[str, str] | None = None,
        bucket: str = "default",
        min_interval_sec: float = 0.0,
        retries: int | None = None,
        timeout: int | None = None,
    ) -> tuple[str, dict[str, str]]:
        raw, resp_headers = self.get_bytes(
            url,
            headers=headers,
            bucket=bucket,
            min_interval_sec=min_interval_sec,
            retries=retries,
            timeout=timeout,
        )
        return raw.decode("utf-8", errors="replace"), resp_headers

    def get_json(
        self,
        url: str,
        *,
        headers: dict[str, str] | None = None,
        bucket: str = "default",
        min_interval_sec: float = 0.0,
        retries: int | None = None,
        timeout: int | None = None,
    ) -> tuple[Any, dict[str, str]]:
        text, resp_headers = self.get_text(
            url,
            headers=headers,
            bucket=bucket,
            min_interval_sec=min_interval_sec,
            retries=retries,
            timeout=timeout,
        )
        return json.loads(text), resp_headers

    def github_headers(self) -> dict[str, str]:
        hdrs = {
            "Accept": "application/vnd.github+json",
            "X-GitHub-Api-Version": "2022-11-28",
        }
        if self.cfg.github_token:
            hdrs["Authorization"] = f"Bearer {self.cfg.github_token}"
        return hdrs

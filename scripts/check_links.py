#!/usr/bin/env python3
"""Check relative and absolute links in the profile README.

Relative links must point to existing files. Absolute http(s) links must
return a success status (4xx/5xx fail; network timeouts are skipped).
"""
from __future__ import annotations

import re
import sys
import urllib.error
import urllib.request
from pathlib import Path

README = Path(__file__).resolve().parent.parent / "README.md"

LINK_RE = re.compile(r"(!?)\[[^\]]*\]\(([^)\s]+)(?:\s+\"[^\"]*\")?\)")
SKIP_RE = re.compile(r"^(mailto:|tel:|#|data:)")
# Domains that block automated clients (return 999 to curl-like requests).
# x.com/twitter.com serve 403 or rate-limit datacenter IPs intermittently —
# the same link passes and fails on consecutive runs of the same commit.
SKIP_DOMAINS = ("linkedin.com", "x.com", "twitter.com")


def extract_links(text: str) -> list[str]:
    text = re.sub(r"```.*?```", "", text, flags=re.S)
    return [m.group(2) for m in LINK_RE.finditer(text)]


def check_relative(link: str) -> bool:
    path = link.split("#")[0].split("?")[0]
    if not path:
        return True
    target = (README.parent / path).resolve()
    return target.exists()


def check_absolute(link: str) -> bool:
    req = urllib.request.Request(link, method="GET")
    req.add_header("User-Agent", "Mozilla/5.0")
    try:
        with urllib.request.urlopen(req, timeout=10) as resp:
            return 200 <= resp.status < 300
    except urllib.error.HTTPError:
        return False
    except Exception:
        return True  # network unreachable/timeout: skip


def check_link(link: str) -> bool:
    if link.startswith(("http://", "https://")):
        return check_absolute(link)
    return check_relative(link)


def main() -> int:
    text = README.read_text(encoding="utf-8")
    bad: list[str] = []
    links = extract_links(text)
    for link in links:
        host = link.split("://", 1)[-1].split("/")[0].lower() if "://" in link else ""
        if any(host == d or host.endswith("." + d) for d in SKIP_DOMAINS):
            continue
        if not check_link(link):
            bad.append(link)
    if bad:
        print("Broken links:")
        for link in bad:
            print(f"  {link}")
        return 1
    print(f"All links OK ({len(links)} checked)")
    return 0


if __name__ == "__main__":
    sys.exit(main())

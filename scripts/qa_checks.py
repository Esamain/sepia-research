#!/usr/bin/env python3
"""Sepia Research site QA checks (run after `npm run build`).
Checks on the built dist/: internal link/asset existence, canonical tags,
meta description presence, no external analytics, robots/sitemap/404 presence.
Fails (exit 1) on any violation. Read-only on artifacts. Stdlib only.
"""
import pathlib, re, sys

DIST = pathlib.Path("dist")
EXPECTED = ["index.html","404.html","services/index.html","about/index.html","process/index.html",
            "ethics/index.html","open-research/index.html","contact/index.html",
            "privacy/index.html","terms/index.html","robots.txt","sitemap.xml"]
LINK_RE = re.compile(r'(?:href|src)="(/[^"#?][^"#]*)"')
errors = []

def main():
    if not DIST.exists():
        print("QA-FAIL: dist/ missing (run build first)"); return 1
    files = {str(p.relative_to(DIST)) for p in DIST.rglob("*") if p.is_file()}
    # 1. expected files present
    for e in EXPECTED:
        if e not in files:
            errors.append(f"missing expected file: {e}")
    # 2. internal link/asset targets exist
    seen=set()
    for p in DIST.rglob("*.html"):
        for m in LINK_RE.finditer(p.read_text(encoding="utf-8")):
            ref=m.group(1)
            if ref in seen: continue
            seen.add(ref)
            # strip trailing slash for dir index
            cand = ref.rstrip("/")
            # also allow /page -> /page/index.html
            base = DIST / cand.lstrip("/")
            ok = base.is_file() or (DIST/cand.lstrip("/")/"index.html").is_file()
            if not ok:
                errors.append(f"broken internal target: {ref} (in {p.relative_to(DIST)})")
    # 3. canonical + meta description + no analytics on every html page
    for p in DIST.rglob("*.html"):
        t=p.read_text(encoding="utf-8")
        if '<meta name="description"' not in t:
            errors.append(f"missing meta description: {p.relative_to(DIST)}")
        if 'rel="canonical"' not in t:
            errors.append(f"missing canonical: {p.relative_to(DIST)}")
        for bad in ("gtag(","google-analytics","googletagmanager","clarity.ms","hotjar",
                     "analytics.js","/analytics","openreplay"):
            if bad in t:
                errors.append(f"analytics/tracking marker present: {bad} in {p.relative_to(DIST)}")
    # 4. essentials
    if "404.html" not in files:
        errors.append("no 404.html")
    if "robots.txt" not in files:
        errors.append("no robots.txt")
    if "sitemap.xml" not in files:
        errors.append("no sitemap.xml")
    if errors:
        print("QA-FAIL:")
        for e in errors: print("  -", e)
        return 1
    print(f"QA-PASS: {len(files)} files, canonical+desc+links+404+robots+sitemap OK")
    return 0

if __name__ == "__main__":
    sys.exit(main())

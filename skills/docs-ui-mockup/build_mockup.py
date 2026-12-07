#!/usr/bin/env python3
"""
build_mockup.py — Docs UI Mockup Packager
==========================================
Takes a built Antora HTML page and produces a fully self-contained shareable
HTML file: CSS inlined, fonts base64-embedded, all JS inlined.

Usage (called by the Claude Code skill, not directly by writers):
    python3 build_mockup.py <built_html_path> <output_html_path>

Arguments:
    built_html_path   Path to the Antora-built .html file
                      e.g. /Users/jane/docs-site-playbook/build/site/[product]/my-page.html
    output_html_path  Where to save the self-contained HTML
                      e.g. /Users/jane/Desktop/my-page-mockup.html
"""

import sys
import re
import base64
from pathlib import Path

def eprint(msg):
    print(msg, file=sys.stderr)

def main():
    if len(sys.argv) != 3:
        eprint("Usage: python3 build_mockup.py <built_html_path> <output_html_path>")
        sys.exit(1)

    built_html_path = Path(sys.argv[1]).resolve()
    output_path     = Path(sys.argv[2]).resolve()

    if not built_html_path.exists():
        eprint(f"ERROR: Built HTML not found: {built_html_path}")
        sys.exit(1)

    # Locate the antora-ui assets folder (sits next to this script)
    script_dir  = Path(__file__).parent
    antora_ui   = script_dir / "antora-ui"

    for required in [antora_ui / "css/site.css", antora_ui / "js/site.js"]:
        if not required.exists():
            eprint(f"ERROR: Required asset missing: {required}")
            eprint("Run the skill setup step or copy the antora-ui folder from the workflow directory.")
            sys.exit(1)

    html = built_html_path.read_text(encoding="utf-8")

    # ── 1. Inline CSS with base64-embedded fonts ──────────────────────────────
    css_content = (antora_ui / "css/site.css").read_text(encoding="utf-8")

    # Rewrite @font-face url(../font/X.woff2) → data URI
    def embed_font(m):
        fname = m.group(1)
        font_path = antora_ui / "font" / fname
        if font_path.exists():
            b64 = base64.b64encode(font_path.read_bytes()).decode("ascii")
            eprint(f"  Embedding font: {fname}")
            return f"url(data:font/woff2;base64,{b64})"
        eprint(f"  WARNING: font not found, skipping: {fname}")
        return m.group(0)

    css_content = re.sub(r'url\(\.\./font/([^)]+\.woff2)\)', embed_font, css_content)

    html = re.sub(
        r'<link[^>]*href="[^"]*/_/css/site\.css"[^>]*>',
        lambda _: f'<style>\n{css_content}\n</style>',
        html
    )

    # ── 2. Inline vendor JS (tippy, icondefs, lume) ───────────────────────────
    def inline_vendor(m):
        src_attr = re.search(r'src="([^"]+)"', m.group(0))
        if not src_attr:
            return m.group(0)
        # resolve relative to the built HTML file's directory
        resolved = (built_html_path.parent / src_attr.group(1)).resolve()
        # also try from the antora-ui vendor folder by filename
        fname = resolved.name
        local = antora_ui / "js/vendor" / fname
        path  = local if local.exists() else (resolved if resolved.exists() else None)
        if not path:
            eprint(f"  WARNING: vendor script not found, skipping: {fname}")
            return m.group(0)
        content = path.read_text(encoding="utf-8")
        eprint(f"  Inlining vendor: {fname} ({len(content)//1024}KB)")
        return f'<script>\n{content}\n</script>'

    html = re.sub(
        r'<script[^>]*src="[^"]*/_/js/vendor/(?:icondefs|lume|tippy)[^"]*"[^>]*></script>',
        inline_vendor,
        html
    )

    # Remove heavy/unneeded scripts
    html = re.sub(r'<script[^>]*src="[^"]*docsearch\.js"[^>]*></script>', '', html)
    html = re.sub(r'<script[^>]*async[^>]*src="[^"]*highlight\.js"[^>]*></script>', '', html)

    # ── 3. Inline site-navigation-data.js ────────────────────────────────────
    # It lives one level up from the page's component folder
    nav_data_path = built_html_path.parent.parent / "site-navigation-data.js"
    if nav_data_path.exists():
        nav_data = nav_data_path.read_text(encoding="utf-8")
        eprint(f"  Inlining: site-navigation-data.js ({len(nav_data)//1024}KB)")
        html = re.sub(
            r'<script[^>]*src="[^"]*site-navigation-data\.js"[^>]*></script>',
            lambda _: f'<script>\n{nav_data}\n</script>',
            html
        )
    else:
        eprint(f"  WARNING: site-navigation-data.js not found at {nav_data_path}")

    # ── 4. Inline site.js — preserve id="site-script" on a dummy element ─────
    js_content = (antora_ui / "js/site.js").read_text(encoding="utf-8")
    eprint(f"  Inlining: site.js ({len(js_content)//1024}KB)")
    replacement = (
        '<script id="site-script" data-ui-root-path=""></script>\n'
        f'<script>\n{js_content}\n</script>'
    )
    html = re.sub(
        r'<script[^>]*(?:src="[^"]*/_/js/site\.js"[^>]*id="site-script"|id="site-script"[^>]*src="[^"]*/_/js/site\.js")[^>]*></script>',
        lambda _: replacement,
        html
    )

    # ── 5. Rewrite any remaining relative /_/ asset refs to empty (best effort) ─
    # Icons etc will be missing but won't break tabs/TOC/fonts
    html = re.sub(r'(src|href)="\.\./+_/', r'\1="', html)

    # ── 6. Save ───────────────────────────────────────────────────────────────
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(html, encoding="utf-8")
    size_kb = output_path.stat().st_size // 1024
    print(f"OK:{output_path}:{size_kb}KB")

if __name__ == "__main__":
    main()

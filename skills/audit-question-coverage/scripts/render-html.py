#!/usr/bin/env python3
"""Render a Question Coverage Audit markdown report as a self-contained interactive HTML file.

Usage:  python3 render-html.py <report.md> [output.html]

No third-party dependencies. Handles the markdown subset the report format uses:
headings, tables, blockquotes, lists, horizontal rules, and inline formatting.
"""
import html
import os
import re
import sys


# ---------- inline ----------

def inline(text):
    """Convert inline markdown to HTML. Code spans are protected from other rules."""
    spans = []

    def stash(m):
        spans.append(m.group(1))
        return f"\x00{len(spans) - 1}\x00"

    text = re.sub(r"`([^`]+)`", stash, text)
    text = html.escape(text, quote=False)
    text = re.sub(r"\[([^\]]+)\]\(([^)]+)\)",
                  r'<a href="\2" target="_blank" rel="noopener">\1</a>', text)
    text = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", text)
    text = re.sub(r"(?<!\*)\*([^*]+)\*(?!\*)", r"<em>\1</em>", text)
    text = re.sub(r"~~([^~]+)~~", r"<del>\1</del>", text)
    return re.sub(r"\x00(\d+)\x00",
                  lambda m: f"<code>{html.escape(spans[int(m.group(1))], quote=False)}</code>",
                  text)


COVERAGE = {"covered": "covered", "partial": "partial", "missing": "missing"}


def coverage_of(cell):
    plain = re.sub(r"[^a-z]", "", cell.lower())
    for key in COVERAGE:
        if key in plain:
            return key
    return ""


def badge(cell):
    kind = coverage_of(cell)
    if not kind:
        return inline(cell)
    label = kind.capitalize()
    remainder = re.sub(r"^\W*" + kind + r"\W*", "", cell.strip(), flags=re.I).strip()
    note = ""
    if remainder:
        note = ' <span class="note">' + inline(remainder) + "</span>"
    return f'<span class="badge {kind}">{label}</span>{note}'


# ---------- blocks ----------

def render_table(rows):
    head, body = rows[0], rows[2:]
    is_questions = [c.strip().lower() for c in head[:3]] == ["#", "question", "coverage"]
    is_keywords = "keywords" in head[0].lower()

    cls = "questions" if is_questions else ("keywords" if is_keywords else "data")
    out = [f'<table class="{cls}">', "<thead><tr>"]
    out += [f"<th>{inline(c)}</th>" for c in head]
    out += ["</tr></thead>", "<tbody>"]

    for r in body:
        if is_questions and len(r) >= 3:
            cov = coverage_of(r[-1])
            out.append(f'<tr class="q" data-cov="{cov}">')
            out.append(f'<td class="num">{inline(r[0])}</td>')
            out.append(f"<td>{inline(r[1])}</td>")
            out.append(f'<td class="cov">{badge(r[-1])}</td>')
        else:
            out.append("<tr>")
            out += [f"<td>{inline(c)}</td>" for c in r]
        out.append("</tr>")
    out += ["</tbody>", "</table>"]
    return "\n".join(out)


def render_list(items, ordered):
    tag = "ol" if ordered else "ul"
    lis = "".join(f"<li>{inline(i)}</li>" for i in items)
    return f"<{tag}>{lis}</{tag}>"


def convert(md):
    """Convert markdown body to HTML, returning (html, headings)."""
    lines = md.split("\n")
    out, headings = [], []
    i, n = 0, len(lines)
    slugs = {}

    def slug(text):
        base = re.sub(r"[^a-z0-9]+", "-", re.sub(r"[`*]", "", text).lower()).strip("-")
        slugs[base] = slugs.get(base, 0) + 1
        return base if slugs[base] == 1 else f"{base}-{slugs[base]}"

    while i < n:
        line = lines[i]
        stripped = line.strip()

        if not stripped:
            i += 1
            continue

        if stripped.startswith("|"):
            rows = []
            while i < n and lines[i].strip().startswith("|"):
                cells = [c.strip() for c in lines[i].strip().strip("|").split("|")]
                rows.append(cells)
                i += 1
            if len(rows) >= 2:
                out.append(render_table(rows))
            continue

        if stripped.startswith(">"):
            buf = []
            while i < n and lines[i].strip().startswith(">"):
                buf.append(re.sub(r"^\s*>\s?", "", lines[i]))
                i += 1
            inner, _ = convert("\n".join(buf))
            out.append(f'<blockquote>{inner}</blockquote>')
            continue

        m = re.match(r"^(#{1,4})\s+(.*)$", stripped)
        if m:
            level, text = len(m.group(1)), m.group(2)
            sid = slug(text)
            if level in (2, 3):
                headings.append((level, text, sid))
            # Only the question groups collapse. They are the ones titled
            # "3.N -> page", and are the bulk of the file. Summary subsections
            # stay open so the reader meets them expanded.
            if level == 3 and "\u2192" in text:
                out.append(
                    f'<section class="group" id="{sid}">'
                    f'<h3 class="toggle" tabindex="0">'
                    f'<span class="chev">\u25be</span>{inline(text)}'
                    f'<span class="gcount"></span></h3><div class="gbody">'
                )
            else:
                out.append(f'<h{level} id="{sid}">{inline(text)}</h{level}>')
            i += 1
            continue

        if re.match(r"^---+$", stripped):
            i += 1
            continue

        m = re.match(r"^(\d+)\.\s+(.*)$", stripped)
        if m:
            items = []
            while i < n and re.match(r"^\s*\d+\.\s+", lines[i]):
                items.append(re.sub(r"^\s*\d+\.\s+", "", lines[i]))
                i += 1
            out.append(render_list(items, True))
            continue

        if re.match(r"^[-*]\s+", stripped):
            items = []
            while i < n and re.match(r"^\s*[-*]\s+", lines[i]):
                items.append(re.sub(r"^\s*[-*]\s+", "", lines[i]))
                i += 1
            out.append(render_list(items, False))
            continue

        buf = []
        while i < n and lines[i].strip() and not re.match(
                r"^\s*(\||>|#{1,4}\s|---+$|\d+\.\s|[-*]\s)", lines[i]):
            buf.append(lines[i].strip())
            i += 1
        if buf:
            out.append(f"<p>{inline(' '.join(buf))}</p>")

    # close group sections
    joined = "\n".join(out)
    parts = joined.split('<section class="group"')
    if len(parts) > 1:
        rebuilt = parts[0]
        for idx, p in enumerate(parts[1:], 1):
            rebuilt += '<section class="group"' + p
            nxt = re.search(r"<h2 ", p)
            if nxt:
                rebuilt = rebuilt[: rebuilt.rindex("<h2 ")] + "</div></section>" + rebuilt[rebuilt.rindex("<h2 "):]
            elif idx == len(parts) - 1:
                rebuilt += "</div></section>"
            else:
                rebuilt += "</div></section>"
        joined = rebuilt
    return joined, headings


CSS = """
:root{--fg:#1c1e21;--muted:#5b6570;--line:#e3e6ea;--bg:#fff;--sub:#f7f8fa;
--miss:#b42318;--missbg:#fef3f2;--part:#b54708;--partbg:#fffaeb;--cov:#067647;--covbg:#ecfdf3;--accent:#0b5cad}
*{box-sizing:border-box}
body{margin:0;font:15px/1.6 -apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,Helvetica,Arial,sans-serif;color:var(--fg);background:var(--bg)}
#wrap{display:flex;align-items:flex-start;max-width:1500px;margin:0 auto}
#toc{position:sticky;top:0;height:100vh;overflow-y:auto;flex:0 0 290px;padding:22px 16px;border-right:1px solid var(--line);background:var(--sub)}
#toc h2{font-size:12px;text-transform:uppercase;letter-spacing:.08em;color:var(--muted);margin:0 0 10px}
#toc a{display:block;padding:4px 8px;color:var(--fg);text-decoration:none;border-radius:5px;font-size:13.5px}
#toc a:hover{background:#eaecf0}
#toc a.l3{padding-left:20px;color:var(--muted);font-size:12.5px}
#toc a.active{background:#e4edf7;color:var(--accent);font-weight:600}
main{flex:1;min-width:0;padding:28px 40px 120px;max-width:1100px}
h1{font-size:27px;line-height:1.25;margin:0 0 6px}
h2{font-size:21px;margin:44px 0 12px;padding-top:14px;border-top:2px solid var(--line)}
h3{font-size:16px;margin:26px 0 10px}
p{margin:11px 0}
code{font:12.5px/1.5 ui-monospace,SFMono-Regular,Menlo,monospace;background:var(--sub);border:1px solid var(--line);border-radius:4px;padding:1px 5px}
a{color:var(--accent)}
table{border-collapse:collapse;width:100%;margin:14px 0;font-size:13.5px}
th,td{border:1px solid var(--line);padding:8px 11px;text-align:left;vertical-align:top}
th{background:var(--sub);font-weight:600;font-size:12.5px}
tbody tr:nth-child(even){background:#fcfcfd}
table.questions td.num{width:44px;color:var(--muted);text-align:right}
table.questions td.cov{width:132px;white-space:nowrap}
table.keywords{background:#fbfcfe}
table.keywords th:first-child,table.keywords td:first-child{width:230px}
blockquote{margin:14px 0;padding:11px 16px;background:var(--sub);border-left:3px solid #c8cdd4;border-radius:0 6px 6px 0;font-size:13.5px}
blockquote p:first-child{margin-top:0}blockquote p:last-child{margin-bottom:0}
.badge{display:inline-block;padding:2px 9px;border-radius:11px;font-size:11.5px;font-weight:650;border:1px solid}
.badge.missing{color:var(--miss);background:var(--missbg);border-color:#fecdc9}
.badge.partial{color:var(--part);background:var(--partbg);border-color:#fedf89}
.badge.covered{color:var(--cov);background:var(--covbg);border-color:#abefc6}
.note{color:var(--muted);font-size:11.5px}
#bar{position:sticky;top:0;z-index:5;background:rgba(255,255,255,.97);backdrop-filter:blur(6px);border-bottom:1px solid var(--line);padding:12px 0 13px;margin-bottom:8px}
#bar .row{display:flex;gap:9px;align-items:center;flex-wrap:wrap}
#q{flex:1;min-width:230px;padding:8px 12px;border:1px solid #ccd2d9;border-radius:7px;font-size:14px}
#q:focus{outline:2px solid #b6d4f0;border-color:var(--accent)}
.chip{padding:6px 13px;border:1px solid #ccd2d9;border-radius:16px;background:#fff;cursor:pointer;font-size:12.5px;font-weight:600;color:var(--muted)}
.chip.on{background:var(--accent);border-color:var(--accent);color:#fff}
.chip.on.missing{background:var(--miss);border-color:var(--miss)}
.chip.on.partial{background:var(--part);border-color:var(--part)}
.chip.on.covered{background:var(--cov);border-color:var(--cov)}
.chip .n{opacity:.6;font-weight:400;margin-left:2px}
.chip.on .n{opacity:.85}
#stats{display:flex;gap:20px;flex-wrap:wrap;margin:16px 0 4px;padding:14px 16px;background:var(--sub);border:1px solid var(--line);border-radius:9px}
#stats div{min-width:74px}
#stats b{display:block;font-size:21px;line-height:1.2}
#stats span{font-size:11.5px;color:var(--muted);text-transform:uppercase;letter-spacing:.05em}
.group>h3{cursor:pointer;user-select:none;display:flex;align-items:center;gap:7px}
.group>h3:hover{color:var(--accent)}
.chev{font-size:11px;color:var(--muted);transition:transform .15s;display:inline-block}
.group.closed .chev{transform:rotate(-90deg)}
.group.closed .gbody{display:none}
.gcount{margin-left:auto;font-size:11.5px;color:var(--muted);font-weight:400}
.hidden{display:none!important}
#empty{display:none;padding:26px;text-align:center;color:var(--muted);background:var(--sub);border-radius:9px;margin-top:18px}
#toTop{position:fixed;right:22px;bottom:22px;padding:9px 14px;border:1px solid var(--line);background:#fff;border-radius:8px;cursor:pointer;box-shadow:0 2px 10px rgba(0,0,0,.09);font-size:13px}
@media print{#toc,#bar,#toTop{display:none}main{max-width:none;padding:0}.group.closed .gbody{display:block}}
@media(max-width:1000px){#toc{display:none}main{padding:20px}}
"""

JS = """
const q=document.getElementById('q'),chips=[...document.querySelectorAll('.chip[data-cov]')],
 groups=[...document.querySelectorAll('.group')],rows=[...document.querySelectorAll('tr.q')];
let active=new Set();
function apply(){
 const t=q.value.trim().toLowerCase();
 rows.forEach(r=>{
  const okCov=!active.size||active.has(r.dataset.cov);
  const okTxt=!t||r.textContent.toLowerCase().includes(t);
  r.classList.toggle('hidden',!(okCov&&okTxt));
 });
 let shown=0;
 groups.forEach(g=>{
  const rs=[...g.querySelectorAll('tr.q')];
  const vis=rs.filter(r=>!r.classList.contains('hidden')).length;
  const c=g.querySelector('.gcount');
  if(rs.length)c.textContent=vis===rs.length?`${rs.length} questions`:`${vis} of ${rs.length}`;
  const hide=rs.length>0&&vis===0&&(t||active.size);
  g.classList.toggle('hidden',hide);
  if(!hide)shown++;
  if((t||active.size)&&vis>0)g.classList.remove('closed');
 });
 document.getElementById('empty').style.display=shown?'none':'block';
}
q.addEventListener('input',apply);
chips.forEach(c=>c.addEventListener('click',()=>{
 const v=c.dataset.cov;
 active.has(v)?active.delete(v):active.add(v);
 c.classList.toggle('on');apply();
}));
document.getElementById('clear').addEventListener('click',()=>{
 q.value='';active.clear();chips.forEach(c=>c.classList.remove('on'));apply();
});
document.querySelectorAll('.group>h3').forEach(h=>{
 const t=()=>h.parentElement.classList.toggle('closed');
 h.addEventListener('click',t);
 h.addEventListener('keydown',e=>{if(e.key==='Enter'||e.key===' '){e.preventDefault();t();}});
});
document.getElementById('collapse').addEventListener('click',()=>{
 const anyOpen=groups.some(g=>!g.classList.contains('closed'));
 groups.forEach(g=>g.classList.toggle('closed',anyOpen));
 document.getElementById('collapse').textContent=anyOpen?'Expand all':'Collapse all';
});
const links=[...document.querySelectorAll('#toc a')];
const obs=new IntersectionObserver(es=>{es.forEach(e=>{if(e.isIntersecting){
 links.forEach(l=>l.classList.toggle('active',l.getAttribute('href')==='#'+e.target.id));}});},
 {rootMargin:'-70px 0px -75% 0px'});
document.querySelectorAll('h2[id],h3[id]').forEach(h=>obs.observe(h));
document.getElementById('toTop').addEventListener('click',()=>scrollTo({top:0,behavior:'smooth'}));
apply();
"""


def main():
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    src = sys.argv[1]
    dst = sys.argv[2] if len(sys.argv) > 2 else os.path.splitext(src)[0] + ".html"

    md = open(src, encoding="utf-8").read()

    m = re.match(r"^#\s+(.*)$", md.split("\n")[0])
    title = m.group(1) if m else "Question Coverage Audit"
    body_md = "\n".join(md.split("\n")[1:])

    body, headings = convert(body_md)

    covs = re.findall(r'<tr class="q" data-cov="(\w*)"', body)
    pages = len(re.findall(r'table class="keywords"', body))

    # Only surface coverage values the report actually uses, so a report that
    # omits Covered questions doesn't render a chip and a stat stuck at zero.
    present = [(k, covs.count(k), var) for k, var in
               (("missing", "--miss"), ("partial", "--part"), ("covered", "--cov"))
               if covs.count(k)]
    stat_cells = "".join(
        f'  <div><b style="color:var({var})">{n}</b>'
        f"<span>{k.capitalize()}</span></div>\n" for k, n, var in present
    )
    chips = "".join(
        f'  <button class="chip {k}" data-cov="{k}">{k.capitalize()} '
        f'<span class="n">{n}</span></button>\n' for k, n, _ in present
    )

    toc = "".join(
        f'<a class="l{lv}" href="#{sid}">{html.escape(re.sub(r"[`*]", "", tx))}</a>'
        for lv, tx, sid in headings
    )

    out = f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{html.escape(title)}</title><style>{CSS}</style></head><body>
<div id="wrap">
<nav id="toc"><h2>Contents</h2>{toc}</nav>
<main>
<h1>{inline(title)}</h1>
<div id="stats">
  <div><b>{len(covs)}</b><span>Open questions</span></div>
{stat_cells}  <div><b>{pages}</b><span>Page groups</span></div>
</div>
<div id="bar"><div class="row">
  <input id="q" type="search" placeholder="Search questions, terms, error strings\u2026" aria-label="Search">
{chips}  <button class="chip" id="clear">Clear</button>
  <button class="chip" id="collapse">Collapse all</button>
</div></div>
<div id="empty">No questions match. Clear the filters to see everything.</div>
{body}
</main></div>
<button id="toTop">\u2191 Top</button>
<script>{JS}</script></body></html>"""

    open(dst, "w", encoding="utf-8").write(out)
    print(f"{dst}  ({len(out) // 1024} KB, {len(covs)} questions, {pages} pages)")


if __name__ == "__main__":
    main()

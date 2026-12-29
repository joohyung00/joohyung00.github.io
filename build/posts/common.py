"""Shared frame for the worked-example posts (build/posts/make.py). A post is one page read top to bottom in the
site's own look: site.css, the site nav, dark and light. Figures are inline SVG / HTML that use only the classes and
variables below (never a hex colour), so one file renders in both modes. A hue marks one thing for the whole post."""
import html, json, os
SITE = "https://joohyung00.github.io"

CSS = """
:root{--p-on:#7c3aed;--p-c2:#10568c;--p-c4:#a83f8a;--p-ok:#17785f;--p-bad:#af2934;--p-deep:#8d8474;--p-mid:#cfc6b3;--p-box:#c3b89f}
html[data-mode="dark"]{--p-on:#c084fc;--p-c2:#7cc4ff;--p-c4:#f078bd;--p-ok:#4cf0c2;--p-bad:#ff7b72;--p-deep:#8c8270;--p-mid:#4a463c;--p-box:#575246}
.on{--c:var(--p-on)}.c2{--c:var(--p-c2)}.c4{--c:var(--p-c4)}.ok{--c:var(--p-ok)}.bad{--c:var(--p-bad)}
.post-head{padding:44px 0 26px;border-bottom:1px solid var(--line)}
.post-head .paper{font-size:14px;color:var(--muted);margin:0}
.post-head h1{font-size:36px;letter-spacing:-.025em;line-height:1.15;margin:6px 0 14px;font-weight:800}
.post-head .lead{font-size:18px;line-height:1.55;max-width:62ch;margin:0 0 14px}
article section.sec{padding:38px 0}
article .lab h2{font-size:17px;line-height:1.3}
article p{max-width:68ch;margin:0 0 14px} article p:last-child{margin-bottom:0}
article b.h,article td.h{color:var(--c);font-weight:650}
.figure{margin:20px 0 22px;overflow-x:auto} .figure:last-child{margin-bottom:0}
.figure>svg{display:block;width:100%;height:auto;min-width:640px}
.figure.narrow{display:none} .figure.narrow>svg{min-width:0}
.trees{display:flex;flex-wrap:wrap;gap:22px 34px;margin:20px 0 22px;align-items:flex-start}
.trees>div{flex:0 0 auto} .trees svg{display:block}
.trees .nm{font-size:14px;font-weight:650;margin-bottom:6px} .trees .nm span{font-weight:400;color:var(--muted)}
.trees .nm.h{color:var(--c)}
.sec>div>:is(.figure,.trees,.tw,.cols,.excerpt,.facts):first-child{margin-top:4px}
article code{font-family:var(--mono);font-size:.9em} .nb{white-space:nowrap}
.note{font-size:13.5px;color:var(--muted);max-width:68ch}
svg text{font-family:var(--sans);font-size:14px;fill:var(--ink)}
svg .s{font-size:13px;fill:var(--muted)} svg .b{font-weight:650} svg .m{text-anchor:middle} svg .e{text-anchor:end} svg .l{font-size:19px}
svg text.h{fill:var(--c);font-weight:650} svg text.halo{paint-order:stroke;stroke:var(--bg);stroke-width:7px;stroke-linejoin:round}
svg .bx{fill:var(--bg);stroke:var(--p-box);stroke-width:1.4} svg .area{fill:var(--surface)}
svg .bx.h{stroke:var(--c);stroke-width:2.2;fill:color-mix(in srgb,var(--c) 12%,var(--bg))} svg .bx.ink{stroke:var(--ink);stroke-width:1.8}
svg .ln{fill:none;stroke:var(--p-mid);stroke-width:1.5} svg .ln.h{stroke:var(--c);stroke-width:2.8} svg .ln.dash{stroke-dasharray:5 5}
svg .ar{fill:none;stroke:var(--p-deep);stroke-width:1.6;marker-end:url(#ah)} svg .ar.h{stroke:var(--c);stroke-width:2.6}
svg .ah{fill:context-stroke} svg .f{fill:var(--p-deep)} svg .f.lo{fill:var(--p-mid)} svg .f.h{fill:var(--c)} svg .f.h.lo{fill:var(--c);opacity:.42}
.tw{overflow-x:auto;margin:20px 0 22px} .tw:last-child{margin-bottom:0}
article table{border-collapse:collapse;font-size:14.5px;width:100%;font-variant-numeric:tabular-nums}
article th{text-align:left;font-weight:650;padding:7px 14px 7px 0;border-top:2px solid var(--p-deep);border-bottom:1px solid var(--p-deep);white-space:nowrap}
article td{padding:7px 14px 7px 0;border-bottom:1px solid var(--line);vertical-align:top} article tbody tr:last-child td{border-bottom:2px solid var(--p-deep)}
article th.n,article td.n{text-align:right} article td.nw{white-space:nowrap}
article td.hit{color:var(--c);font-weight:700;background:color-mix(in srgb,var(--c) 14%,var(--bg))}
.excerpt{font-family:var(--mono);font-size:12.5px;line-height:1.6;white-space:pre-wrap;background:var(--surface);border-left:3px solid var(--p-mid);padding:12px 16px;margin:20px 0 22px;overflow-wrap:anywhere}
.excerpt.code{white-space:pre;overflow-x:auto;overflow-wrap:normal}
.excerpt.h{border-left-color:var(--c)}
.cols{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:18px;margin:20px 0 22px} .cols .excerpt{margin:0;height:100%}
.ask{font-size:20px;line-height:1.5;font-weight:500;max-width:46ch;margin:0 0 18px} .ask u{text-decoration-thickness:3px;text-underline-offset:5px;text-decoration-color:var(--c)}
.facts{display:grid;grid-template-columns:max-content minmax(0,1fr);column-gap:28px;margin:6px 0 20px}
.facts>div{padding:12px 0;border-top:1px solid var(--line)} .facts>div:nth-child(-n+2){border-top:0}
.facts .k{font-size:23px;font-weight:700;letter-spacing:-.01em;white-space:nowrap;font-variant-numeric:tabular-nums;line-height:1.3} .facts .v{padding-top:16px}
@media(max-width:860px){.post-head h1{font-size:29px}.post-head .lead{font-size:16.5px}.cols{grid-template-columns:1fr}.lab{margin-bottom:2px}.ask{font-size:18px}}
@media(max-width:640px){.figure.wide{display:none}.figure.narrow{display:block}article table{font-size:13.5px}article th{white-space:normal}article th,article td{padding-right:9px}}
@media(max-width:480px){.facts{grid-template-columns:1fr}.facts .v{padding:0 0 12px;border-top:0}.facts .k{padding-bottom:2px}.facts>div:nth-child(2){padding-top:0}}
"""

def esc(s): return html.escape(s, quote=False)

def page(slug, title, paper, lead, links, body, desc):
    lk = "".join(f'<a href="{u}">{t}</a>' for t, u in links)
    return f"""<!DOCTYPE html>
<html lang="en" data-mode="light">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{SITE}/mypages/{slug}.html">
<meta property="og:type" content="article"><meta property="og:title" content="{title}"><meta property="og:description" content="{desc}">
<link rel="icon" href="../assets/img/kirby.ico">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&family=IBM+Plex+Mono:wght@400;500;600&display=swap" rel="stylesheet">
<link rel="stylesheet" href="../assets/site.css">
<style>{CSS}</style>
<script>(function(){{try{{var m=localStorage.getItem('mode');if(!m&&window.matchMedia&&window.matchMedia('(prefers-color-scheme: dark)').matches)m='dark';if(m)document.documentElement.setAttribute('data-mode',m);}}catch(e){{}}}})();</script>
</head>
<body id="top">
<div class="nav"><div class="in">
  <a class="brand" href="../#top">Joohyung Yun</a>
  <nav aria-label="Pages"><a href="../talks/">Talks</a><a href="../seminars/">Seminars</a><a href="../mypages/" class="on">Posts</a><a href="../assets/cv/cv.pdf" title="Curriculum vitae (PDF)">CV ↗</a></nav>
  <button class="themeToggle" type="button" title="Toggle dark mode" aria-label="Toggle dark mode">☾</button>
</div></div>
<svg width="0" height="0" style="position:absolute" aria-hidden="true"><defs><marker id="ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" markerUnits="userSpaceOnUse" orient="auto"><path d="M0 0L10 5L0 10z" class="ah"/></marker></defs></svg>
<div class="wrap">
<header class="post-head">
  <p class="paper">{paper}</p>
  <h1>{title}</h1>
  <!-- mypage:content -->
  <p class="lead">{lead}</p>
  <div class="links">{lk}</div>
</header>
<article>
{body}
</article>
<!-- /mypage:content -->
<footer><span><a href="../mypages/">all posts</a></span><span><a href="#top">top ↑</a></span></footer>
</div>
<script src="../assets/site.js" defer></script>
<script>document.querySelectorAll('.figure[data-end]').forEach(function(f){{f.scrollLeft=f.scrollWidth}})</script>
</body>
</html>
""".replace('markerWidth="7" markerHeight="7" markerUnits="userSpaceOnUse"', 'markerWidth="11" markerHeight="11" markerUnits="userSpaceOnUse"')

def sec(title, *parts):
    return f'<section class="sec"><div class="lab"><h2>{title}</h2></div><div>\n' + "\n".join(parts) + "\n</div></section>"

def p(s): return f"<p>{s}</p>"
def note(s): return f'<p class="note">{s}</p>'
def svg(h, inner, label, w=780, x0=0): return f'<div class="figure"><svg viewBox="{x0-2} 0 {w+4} {h}" role="img" aria-label="{label}">{inner}</svg></div>'
def svg2(wide, narrow, label):
    """Two drawings of the same figure: (height, inner) at 780 wide, and at 360 wide for phones."""
    a = svg(wide[0], wide[1], label).replace('class="figure"', 'class="figure wide"')
    return a + svg(narrow[0], narrow[1], label, w=360).replace('class="figure"', 'class="figure narrow"')
def T(x, y, s, c=""): return f'<text x="{x}" y="{y}" class="{c}">{esc(s)}</text>'
def R(x, y, w, h, c="bx", r=6): return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" class="{c}"/>'
def P(d, c="ln"): return f'<path d="{d}" class="{c}"/>'
def H(s, hue): return f'<b class="h {hue}">{s}</b>'
def facts(rows): return '<div class="facts">' + "".join(f'<div class="k">{k}</div><div class="v">{v}</div>' for k, v in rows) + "</div>"
def table(head, rows):
    """cell: str, or (str, class)"""
    def cell(c, t):
        if isinstance(c, tuple): return f'<{t} class="{c[1]}">{c[0]}</{t}>'
        return f"<{t}>{c}</{t}>"
    return ('<div class="tw"><table><thead><tr>' + "".join(cell(c, "th") for c in head) + "</tr></thead><tbody>"
            + "".join("<tr>" + "".join(cell(c, "td") for c in r) + "</tr>" for r in rows) + "</tbody></table></div>")

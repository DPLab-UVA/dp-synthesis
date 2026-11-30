"""Renders index.html from papers.json. Run: python3 build.py"""

import html
import json
import pathlib

ROOT = pathlib.Path(__file__).parent
CSS = """
:root {
  --bg: #fbfbf9; --fg: #1d2433; --muted: #5b6475; --line: #e3e5ea;
  --card: #ffffff; --accent: #c35a1a; --link: #1f4e8c;
}
@media (prefers-color-scheme: dark) {
  :root:not([data-theme="light"]) {
    --bg: #14171d; --fg: #e6e8ec; --muted: #9aa3b2; --line: #2a2f39;
    --card: #1b1f27; --accent: #f08a4b; --link: #8bb4f0;
  }
}
:root[data-theme="dark"] {
  --bg: #14171d; --fg: #e6e8ec; --muted: #9aa3b2; --line: #2a2f39;
  --card: #1b1f27; --accent: #f08a4b; --link: #8bb4f0;
}
* { box-sizing: border-box; }
body {
  margin: 0; background: var(--bg); color: var(--fg);
  font: 16px/1.6 -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif;
}
main { max-width: 860px; margin: 0 auto; padding: 48px 16px 64px; }
h1 { font-size: 2rem; line-height: 1.2; margin: 0 0 12px; }
h2 { font-size: 1.2rem; margin: 48px 0 16px; padding-bottom: 6px; border-bottom: 1px solid var(--line); }
h2 .count { color: var(--muted); font-weight: 400; font-size: .9rem; }
p { margin: 0 0 12px; }
a { color: var(--link); text-decoration: none; }
a:hover { text-decoration: underline; }
.lead { color: var(--muted); font-size: 1.05rem; }
nav { display: flex; flex-wrap: wrap; gap: 6px 18px; margin: 20px 0 0; font-size: .95rem; }
.card {
  background: var(--card); border: 1px solid var(--line); border-radius: 8px;
  padding: 16px 20px; margin-bottom: 14px;
}
.card h3 { font-size: 1.02rem; margin: 0 0 4px; line-height: 1.35; }
.meta { color: var(--muted); font-size: .92rem; margin-bottom: 8px; }
.venue { color: var(--accent); font-weight: 600; }
.links { font-size: .92rem; display: flex; flex-wrap: wrap; gap: 4px 14px; margin-top: 6px; }
.talk { display: flex; gap: 20px; align-items: center; flex-wrap: wrap; }
.talk .body { flex: 1 1 320px; }
.btn {
  display: inline-block; padding: 6px 14px; border-radius: 6px;
  border: 1px solid var(--accent); color: var(--accent); font-weight: 600; font-size: .92rem;
}
.btn:hover { background: var(--accent); color: var(--bg); text-decoration: none; }
footer { margin-top: 56px; color: var(--muted); font-size: .85rem; }
"""


def e(s):
  return html.escape(s, quote=True)


def talk_card(t):
  return f"""<div class="card talk">
  <div class="body">
    <h3>{e(t['title'])}</h3>
    <div class="meta"><span class="venue">{e(t['venue'])}</span> · {e(t['where'])} · {e(t['speaker'])}</div>
  </div>
  <div class="links">
    <a class="btn" href="{e(t['slides'])}">View slides</a>
    <a class="btn" href="{e(t['pdf'])}">PDF</a>
  </div>
</div>"""


def paper_card(p):
  links = "\n    ".join(f'<a href="{e(u)}">{e(n)}</a>' for n, u in p["links"])
  return f"""<div class="card">
  <h3>{e(p['title'])}</h3>
  <div class="meta"><span class="venue">{e(p['venue'])}</span> · {e(p['authors'])}</div>
  <p>{e(p['summary'])}</p>
  <div class="links">
    {links}
  </div>
</div>"""


def main():
  d = json.loads((ROOT / "papers.json").read_text())
  secs = d["sections"]
  nav = " ".join(f'<a href="#{s["id"]}">{e(s["title"])}</a>' for s in secs)
  body = [
      '<h2 id="talks">Talks</h2>',
      *map(talk_card, d["talks"]),
  ]
  for s in secs:
    body.append(
        f'<h2 id="{s["id"]}">{e(s["title"])} <span class="count">({len(s["papers"])})</span></h2>'
    )
    if s.get("intro"):
      body.append(f'<p class="lead">{e(s["intro"])}</p>')
    body += map(paper_card, s["papers"])
  out = f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>DP Data Synthesis</title>
<meta name="description" content="Research on differentially private synthetic data across tables, images, text, code, trajectories, time series, and network traces: papers, code, and talks.">
<style>{CSS}</style>
</head>
<body>
<main>

<h1>Differentially Private Data Synthesis</h1>
<p class="lead">Papers, code, and talks on generating synthetic data with differential privacy,
from the UVA DP Lab (Tianhao Wang's group) and collaborators.</p>
<p>Several of the tabular methods are being contributed to
<a href="https://github.com/google-parfait/dpsynth">DPSynth</a>, an open-source library for
DP synthetic data.</p>
<nav><a href="#talks">Talks</a> {nav}</nav>

{chr(10).join(body)}

<footer>UVA DP Lab · Department of Computer Science, University of Virginia</footer>
</main>
</body>
</html>
"""
  (ROOT / "index.html").write_text(out)


if __name__ == "__main__":
  main()

"""Build the legal and policy pages of mathstutor.co.uk.

Run from the repository root:  python3 tools/build_legal.py
Edit the wording in tools/legal_content.py, then run this again.
Each page gets the shared header and footer plus a side menu of all policies.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from build_pages import FONTS, FOOTER, header  # noqa: E402
from legal_content import PAGES, UPDATED  # noqa: E402


def side_nav(current):
    links = []
    for p in PAGES:
        cur = ' aria-current="page"' if p["slug"] == current else ""
        links.append(f'<li><a href="{p["slug"]}.html"{cur}>{p["short"]}</a></li>')
    return ('<nav class="policy-nav" aria-label="Policies"><h2>Policies</h2><ul>'
            + "".join(links) + "</ul></nav>")


def build(p):
    canonical = f'https://mathstutor.co.uk/{p["slug"]}.html'
    return f'''<!DOCTYPE html>
<html lang="en-GB">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{p["title"]} | mathstutor.co.uk</title>
<meta name="description" content="{p["desc"]}">
<link rel="canonical" href="{canonical}">
{FONTS}
</head>
<body class="page">
{header("")}
<main id="mainContent">
<section class="articles-hero policy-hero">
  <div class="container">
    <nav class="breadcrumb" aria-label="Breadcrumb"><ol><li><a href="index.html">Home</a></li><li>Policies</li><li aria-current="page">{p["short"]}</li></ol></nav>
    <h1>{p["title"]}</h1>
    <p>{p["intro"]}</p>
    <p class="policy-meta">Last updated {UPDATED}</p>
  </div>
</section>
<div class="container policy-main">
  <div class="policy-grid">
    <article class="policy-body">
{p["body"].strip()}
    </article>
    {side_nav(p["slug"])}
  </div>
</div>
</main>
{FOOTER}
</body>
</html>
'''


if __name__ == "__main__":
    for p in PAGES:
        open(f'{p["slug"]}.html', "w", encoding="utf-8").write(build(p))
        print("built", p["slug"] + ".html")

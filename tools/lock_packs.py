"""Mark question packs as free or members-only across the site.

Run from the repository root:  python3 tools/lock_packs.py

Rule: the first topic of each section, and of each group of related topics within a section (GROUP_STARTS),
is free; every other topic is members only.
A first topic only goes free once both of its PDFs are in packs/ (packs/<file>-questions.pdf and
packs/<file>-answers.pdf). Until then it stays members only and is listed as "waiting" when this runs,
so the site never links to a file that is not there.
- assets/packs.json gets "free": true/false on every topic. Locked topics keep their
  file names under "file" but have no public "q"/"a" links.
- Each course page shows download links for free topics and a "Members only"
  button for the rest. The HTML topic list must be in the same order as packs.json.
Members-only PDFs are NOT kept in this public repository. Until they are moved to private
storage (e.g. a private Supabase bucket), the only copies are in this repository's git history:
restore one with  git show 472f1b6^:packs/<file>-questions.pdf > packs/<file>-questions.pdf
"""
import html as H
import json
import os
import re

PACKS = "assets/packs.json"

FREE_HTML = ('<div class="pack-downloads">\n'
             '              <a href="packs/{file}-questions.pdf" download aria-label="Download {title} workbook (PDF)">Workbook (PDF)</a>\n'
             '              <a href="packs/{file}-answers.pdf" download aria-label="Download {title} worked solutions (PDF)">Worked solutions (PDF)</a>\n'
             '            </div>')
LOCK_HTML = ('<div class="pack-downloads pack-locked">\n'
             '              <a class="btn-members" href="login.html?next=packs" aria-label="Members only: log in to download {title}">Members only</a>\n'
             '            </div>')


# Group starts: within a section, each of these topics begins a new group of related topics,
# and the first topic of every group is free (as well as the first topic of every section).
# Use "Section heading|Topic title" where a title appears in more than one section.
_AL_PURE = {"Mathematical Proof", "Quadratics", "Straight Lines and Circles", "Binomial Expansion", "Trigonometry",
            "Exponentials and Logarithms", "Differentiation", "Integration and Area", "Vectors in Two and Three Dimensions"}
_AL_STATS = {"Probability and Conditional Events", "The Normal Distribution"}
_AL_MECH = {"Forces and Connected Particles", "Moments and Equilibrium"}
_GCSE = {"Expressions and Formulae", "Ratio, Proportion and Units", "Angles, Shapes and Constructions",
         "Probability and Sample Spaces", "Data, Averages and Charts",
         "Algebra and Graphs", "Geometry and Measures", "Surds, Indices and Recurring Decimals",
         "Rearranging, Proof and Functions", "Bounds, Compound Measures and Rates",
         "Circle Theorems and Circle Equations", "Conditional Probability and Venn Diagrams"}
_FM_PURE = {"Complex Number Arithmetic", "Matrix Arithmetic and Transformations", "Polynomial Roots and Finite Sums",
            "Rational Functions and Inequalities", "Further Calculus", "Further Vectors", "Polar Coordinates",
            "Hyperbolic Functions", "First and Second Order Differential Equations"}
_FM_MECH = {"Momentum and Impulse", "Work, Energy, Power and Elasticity", "Centres of Mass"}
GROUP_STARTS = {
    "aqa-a-level-maths-question-packs": _AL_PURE | _AL_STATS | _AL_MECH,
    "ocr-a-level-maths-question-packs": _AL_PURE | _AL_STATS | _AL_MECH,
    "ocr-mei-a-level-maths-question-packs": _AL_PURE | _AL_STATS | _AL_MECH,
    "edexcel-a-level-maths-question-packs": {"Trigonometry", "Differentiation", "Proof, Indices and Surds",
        "Straight Lines and Circles", "Binomial Expansion", "Integration and Area",
        "Sequences, Series and General Binomial Expansion", "Radians and Advanced Trigonometry",
        "Advanced Differentiation"},
    "aqa-gcse-maths-question-packs": _GCSE,
    "edexcel-gcse-maths-question-packs": _GCSE,
    "ocr-gcse-maths-question-packs": _GCSE,
    "eduqas-gcse-maths-question-packs": _GCSE,
    "aqa-a-level-further-maths-question-packs": _FM_PURE | _FM_MECH | {"Continuous and Mixed Random Variables",
        "One-sample t Tests", "Linear Programming and Simplex", "Zero-sum Games"},
    "ocr-a-level-further-maths-question-packs": _FM_PURE | _FM_MECH | {"Geometric Distribution",
        "Continuous Random Variables", "Normal Tests and Confidence Intervals", "Chi-squared Tests for Association",
        "Sign and Wilcoxon Tests", "Graph Theory", "Network Algorithms", "Graphical Linear Programming",
        "Binary Operations and Groups", "Vector Products and Triple Products"},
    "ocr-mei-a-level-further-maths-question-packs": _FM_PURE | {"Work, Energy and Power", "Momentum and Impulse",
        "Circular Motion", "Centres of Mass by Integration", "Geometric Distribution",
        "Correlation and Linear Regression", "Continuous Random Variables", "Confidence Intervals and Paired Data"},
    "edexcel-a-level-further-maths-question-packs": {"Complex Powers and Roots", "Core Pure|Further Calculus",
        "Polar Coordinates", "Differential Equations"},
    "edexcel-level-2-extended-maths-question-packs": {"Coordinate Geometry", "Indices and Surds", "Circle Theorems",
        "Sets and Conditional Probability"},
}


def slug_of(path):
    return re.sub(r"-(questions|answers)\.pdf$", "", path.split("/")[-1])


def public(file):
    return all(os.path.exists(f"packs/{file}-{k}.pdf") for k in ("questions", "answers"))


def main():
    data = json.load(open(PACKS, encoding="utf-8"))
    waiting = []
    for page, course in data.items():
        flags = []
        for sec in course["sections"]:
            for i, t in enumerate(sec["topics"]):
                if "file" not in t:
                    t["file"] = slug_of(t.get("q") or t.get("a"))
                gs = GROUP_STARTS.get(page, ())
                start = i == 0 or t["t"] in gs or f"{sec['h']}|{t['t']}" in gs
                free = start and public(t["file"])
                if start and not free:
                    waiting.append(f"{page}: {t['t']} ({t['file']})")
                t["free"] = free
                if free:
                    t["q"] = f"packs/{t['file']}-questions.pdf"
                    t["a"] = f"packs/{t['file']}-answers.pdf"
                else:
                    t.pop("q", None)
                    t.pop("a", None)
                flags.append(t)

        path = page + ".html"
        html = open(path, encoding="utf-8").read()
        items = iter(flags)

        def repl(m):
            block = m.group(0)
            t = next(items)
            title = re.search(r"<h3>(.*?)</h3>", block).group(1)
            assert H.unescape(title) == t["t"], f"{page}: HTML has {title!r}, packs.json has {t['t']!r}"
            new = (FREE_HTML.replace("{file}", t["file"]) if t["free"] else LOCK_HTML).replace("{title}", title)
            return re.sub(r'<div class="pack-downloads[^"]*">.*?</div>', new, block, flags=re.S)

        html = re.sub(r"<li>\s*<div>\s*<h3>.*?</li>", repl, html, flags=re.S)
        assert next(items, None) is None, f"{page}: more topics in packs.json than on the page"
        open(path, "w", encoding="utf-8").write(html)
    json.dump(data, open(PACKS, "w", encoding="utf-8"), ensure_ascii=False, separators=(",", ":"))
    if waiting:
        print(f"{len(waiting)} first-of-group topics stay members only until their PDFs are added to packs/:")
        for w in waiting:
            print("  " + w)


if __name__ == "__main__":
    main()

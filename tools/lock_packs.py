"""Mark question packs as free or members-only across the site.

Run from the repository root:  python3 tools/lock_packs.py

Rule: the first topic of each section, and of each group of related topics within a section (GROUP_STARTS),
is free; every other topic is members only. A group (or section) with only one topic is not freed, so every
group has at least one free and one members-only topic.
A first topic only goes free once both of its PDFs are in packs/ (packs/<file>-questions.pdf and
packs/<file>-answers.pdf). Until then it stays members only and is listed as "waiting" when this runs,
so the site never links to a file that is not there.
- assets/packs.json gets "free": true/false on every topic. Locked topics keep their
  file names under "file" but have no public "q"/"a" links.
- Each course page shows download links for free topics and a "Register / Login"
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
             '              <a class="btn-members" href="login.html?next=packs" aria-label="Register or log in to download {title}">Register / Login</a>\n'
             '            </div>')


# Group starts: within a section, each of these topics begins a new group of related topics,
# and the first topic of every group is free (as well as the first topic of every section).
# Use "Section heading|Topic title" where a title appears in more than one section.
_AL_PURE = {"Mathematical Proof", "Quadratics", "Straight Lines and Circles", "Binomial Expansion", "Trigonometry",
            "Differentiation", "Integration and Area"}
_AL_STATS = {"Probability and Conditional Events", "The Normal Distribution"}
_AL_MECH = {"Forces and Connected Particles"}
_GCSE = {"Expressions and Formulae", "Ratio, Proportion and Units", "Perimeter, Area, Volume and Elevations",
         "Probability and Sample Spaces", "Functions and Graphical Solutions",
         "Surds, Indices and Recurring Decimals", "Nonlinear Graphs and Graph Transformations",
         "Circle Theorems and Circle Equations", "Conditional Probability and Venn Diagrams"}
_FM_PURE = {"Argand Diagrams and Loci", "Matrix Arithmetic and Transformations", "Polynomial Roots and Finite Sums",
            "Further Calculus", "First and Second Order Differential Equations"}
_FM_MECH = {"Work, Energy, Power and Elasticity", "Centres of Mass"}
GROUP_STARTS = {
    "aqa-a-level-maths-question-packs": _AL_PURE | _AL_STATS | _AL_MECH,
    "ocr-a-level-maths-question-packs": _AL_PURE | _AL_STATS | _AL_MECH,
    "ocr-mei-a-level-maths-question-packs": _AL_PURE | _AL_STATS | _AL_MECH,
    "edexcel-a-level-maths-question-packs": {"Differentiation", "Straight Lines and Circles", "Binomial Expansion",
        "Integration and Area", "Radians and Advanced Trigonometry", "Advanced Differentiation"},
    "aqa-gcse-maths-question-packs": _GCSE,
    "edexcel-gcse-maths-question-packs": _GCSE,
    "ocr-gcse-maths-question-packs": _GCSE,
    "eduqas-gcse-maths-question-packs": _GCSE,
    "aqa-a-level-further-maths-question-packs": _FM_PURE | _FM_MECH | {"Rational Functions and Inequalities",
        "Further Vectors", "Continuous and Mixed Random Variables", "One-sample t Tests",
        "Linear Programming and Simplex", "Zero-sum Games"},
    "ocr-a-level-further-maths-question-packs": _FM_PURE | _FM_MECH | {"Polar Coordinates", "Geometric Distribution",
        "Continuous Random Variables", "Chi-squared Tests for Association", "Sign and Wilcoxon Tests",
        "Network Algorithms", "Graphical Linear Programming", "Vector Products and Triple Products"},
    "ocr-mei-a-level-further-maths-question-packs": _FM_PURE | {"Polar Coordinates", "Momentum and Impulse",
        "Circular Motion", "Centres of Mass by Integration", "Geometric Distribution",
        "Correlation and Linear Regression", "Continuous Random Variables", "Confidence Intervals and Paired Data"},
    "edexcel-a-level-further-maths-question-packs": {"Complex Powers and Roots", "Core Pure|Further Calculus",
        "Polar Coordinates", "Conic Sections: Ellipses and Hyperbolas", "The t-Formulae", "Methods in Calculus",
        "Reducible Differential Equations", "Further Complex Numbers", "Further Matrix Algebra",
        "Geometric and Negative Binomial Distributions", "Central Limit Theorem", "Probability Generating Functions",
        "Continuous Distributions", "Estimators and Confidence Intervals", "Elastic Strings and Springs",
        "Elastic Collisions in Two Dimensions", "Further Centres of Mass", "Further Kinematics",
        "Minimum Spanning Trees and Shortest Paths", "The Travelling Salesman Problem", "Linear Programming",
        "Flows in Networks", "Game Theory", "Decision Analysis"},
    "wjec-gcse-maths-numeracy-question-packs": {"Indices and Standard Form", "Calculating with Confidence",
        "Interpreting and Presenting Information", "Sequences", "Angle Facts", "Perimeter, Area and Volume",
        "Symmetry and Transformations", "Probability of a Single Event"},
    "wjec-a-level-maths-question-packs": {"Coordinate Geometry: Lines and Circles", "Trigonometry", "Differentiation",
        "Probability", "Parametric Equations", "Further Trigonometry", "Further Integration",
        "Friction, Inclined Planes and Connected Particles"},
    "wjec-a-level-further-maths-question-packs": {"Matrices and Transformations", "Correlation and Regression",
        "Circular Motion", "3×3 Matrices and Linear Systems", "Further Calculus", "Hyperbolic Functions",
        "Hypothesis Tests", "Centres of Mass"},
    "edexcel-level-2-extended-maths-question-packs": {"Indices and Surds", "Circle Theorems"},
}


SUB_HTML = ('<div class="pack-sub">\n'
            '                <p class="pack-sub-t"><span class="pack-sub-n">{n}</span>{title}</p>\n'
            '                {dl}\n'
            '              </div>')


def subs_html(t):
    rows = []
    for i, s in enumerate(t["subs"], 1):
        assert not re.search(r"[$\\]", s["t"]), f"Raw LaTeX in title {s['t']!r}: website titles are plain text, not typeset"
        title = H.escape(s["t"], quote=False)
        dl = (FREE_HTML.replace("{file}", s["file"]) if s["free"] else LOCK_HTML).replace("{title}", title)
        rows.append(SUB_HTML.format(n=i, title=title, dl=dl.replace("\n              ", "\n                  ").replace("\n            </div>", "\n                </div>")))
    return '<div class="pack-subs">\n              ' + "\n              ".join(rows) + "\n            </div>"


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
            gs = GROUP_STARTS.get(page, ())
            starts = [i == 0 or t["t"] in gs or f"{sec['h']}|{t['t']}" in gs for i, t in enumerate(sec["topics"])]
            # Every group must keep at least one members-only topic: a group of one is not freed.
            n = len(starts)
            starts = [s and i + 1 < n and not starts[i + 1] for i, s in enumerate(starts)]
            for i, t in enumerate(sec["topics"]):
                if "subs" in t:
                    # Split topic: the first subtopic is free (once its PDFs are public), the rest are members only.
                    for j, sub in enumerate(t["subs"]):
                        sub["free"] = j == 0 and len(t["subs"]) > 1 and public(sub["file"])
                        if j == 0 and not sub["free"]:
                            waiting.append(f"{page}: {t['t']} / {sub['t']} ({sub['file']})")
                        if sub["free"]:
                            sub["q"] = f"packs/{sub['file']}-questions.pdf"
                            sub["a"] = f"packs/{sub['file']}-answers.pdf"
                        else:
                            sub.pop("q", None)
                            sub.pop("a", None)
                    t["free"] = t["subs"][0]["free"]
                    for k in ("q", "a", "file"):
                        t.pop(k, None)
                    flags.append(t)
                    continue
                if "file" not in t:
                    t["file"] = slug_of(t.get("q") or t.get("a"))
                start = starts[i]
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
            if "subs" in t:
                new = subs_html(t)
            else:
                new = (FREE_HTML.replace("{file}", t["file"]) if t["free"] else LOCK_HTML).replace("{title}", title)
            # Everything after the title block (downloads or a subtopic list) is regenerated.
            head = re.match(r"<li>\s*<div>.*?</div>", block, flags=re.S).group(0)
            return head + "\n            " + new + "\n          </li>"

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

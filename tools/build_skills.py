#!/usr/bin/env python3
"""Builds the two skills from the bootcamp: the practice-questions bank from the steps,
the job-record checker's copy of the standard, and the upload-ready ZIPs.
Run from anywhere:  python3 tools/build_skills.py   (maintainers only)
"""
import glob, json, os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "skills", "practice-questions", "scripts"))
from practice import parse_readme
out = {"note": "Built from the steps' README files by tools/build_skills.py. Do not edit by hand.", "steps": {}}
for p in sorted(glob.glob(os.path.join(ROOT, "step-*", "README.md"))):
    t = open(p, encoding="utf-8").read()
    if "## Practice questions" not in t: continue
    s = re.search(r"step-(\d\d)-", p).group(1)
    title = t.splitlines()[0].lstrip("# ").strip()
    out["steps"][s] = {"title": title, "questions": parse_readme(t)}
dst = os.path.join(ROOT, "skills", "practice-questions", "references", "questions.json")
json.dump(out, open(dst, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("wrote", dst, {k: len(v["questions"]) for k, v in out["steps"].items()})

# The job-record checker carries a copy of the standard, so it works without the bootcamp's files.
import shutil, zipfile
src = os.path.join(ROOT, "docs", "final-job-assessment.md")
std = os.path.join(ROOT, "skills", "job-record-checker", "references", "standard.md")
txt = open(src, encoding="utf-8").read()
txt = re.sub(r"\]\((?!http)[^)]*\)", "]", txt)  # links point into the repo; keep the words only
open(std, "w", encoding="utf-8").write("<!-- Copied from docs/final-job-assessment.md by tools/build_skills.py. Do not edit by hand. -->\n" + txt)
print("wrote", std)

# Upload-ready ZIPs: the skill folder sits at the top of each ZIP, as Claude expects.
for name in ("practice-questions", "job-record-checker"):
    base = os.path.join(ROOT, "skills", name); zp = os.path.join(ROOT, "skills", f"{name}.zip")
    with zipfile.ZipFile(zp, "w", zipfile.ZIP_DEFLATED) as z:
        for d, dirs, files in os.walk(base):
            dirs[:] = [x for x in dirs if x != "__pycache__"]
            for f in sorted(files):
                p = os.path.join(d, f); z.write(p, os.path.join(name, os.path.relpath(p, base)))
    print("wrote", zp)

# Copies OpenCode finds on its own: it looks for .agents/skills/ in the folder it opens and every folder above it,
# so a learner who opens inkwell-desk/ (or any folder in their clone) gets both skills.
for name in ("practice-questions", "job-record-checker"):
    dst = os.path.join(ROOT, ".agents", "skills", name)
    shutil.rmtree(dst, ignore_errors=True)
    shutil.copytree(os.path.join(ROOT, "skills", name), dst, ignore=shutil.ignore_patterns("__pycache__"))
    print("copied", dst)

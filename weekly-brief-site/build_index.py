"""Combine issues/*.json into issues.json (newest first) for the static site."""
import json, glob, os
here = os.path.dirname(os.path.abspath(__file__))
out = []
for f in glob.glob(os.path.join(here, "issues", "*.json")):
    d = json.load(open(f, encoding="utf-8"))
    d["id"] = os.path.splitext(os.path.basename(f))[0]
    out.append(d)
out.sort(key=lambda d: d.get("date", ""), reverse=True)
json.dump(out, open(os.path.join(here, "issues.json"), "w", encoding="utf-8"), ensure_ascii=False)
print(len(out), "issues")

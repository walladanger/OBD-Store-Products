import glob, os, re
import sys

root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
bad = 0
for f in glob.glob(os.path.join(root, "site-export", "**", "*.html"), recursive=True):
    s = open(f, encoding="utf-8").read()
    for l in re.findall(r'(?:href|src)="([^"]+)"', s):
        if l.startswith(("http", "#", "data:", "mailto:")) or "${" in l:
            continue
        p = os.path.normpath(os.path.join(os.path.dirname(f), l.split("#")[0]))
        if not os.path.exists(p):
            print("MISSING", os.path.relpath(f, root), "->", l)
            bad += 1
print("checked", len(glob.glob(os.path.join(root, "site-export", "**", "*.html"), recursive=True)), "html files,", bad, "missing")
sys.exit(1 if bad else 0)

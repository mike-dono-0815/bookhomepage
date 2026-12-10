"""Stamp the CSS and JS links in every page with a hash of the file's content.

Run from the bookhomepage folder after editing assets/styles.css or assets/main.js:
    python tools/bump_assets.py

GitHub Pages lets browsers keep assets for 10 minutes. Without a changing
?v= stamp, a visitor can get the new HTML with the old stylesheet, which can
show broken layouts (for example both header button labels at once).
"""
import hashlib
import pathlib
import re

ROOT = pathlib.Path(__file__).resolve().parent.parent
ASSETS = ["assets/styles.css", "assets/main.js"]

stamps = {a: hashlib.sha1((ROOT / a).read_bytes()).hexdigest()[:8] for a in ASSETS}

for page in sorted(ROOT.glob("*.html")):
    with open(page, encoding="utf-8", newline="") as f:  # keep line endings as they are
        text = f.read()
    new = text
    for asset, stamp in stamps.items():
        new = re.sub(r'"/%s(\?v=[0-9a-f]+)?"' % re.escape(asset), '"/%s?v=%s"' % (asset, stamp), new)
    if new != text:
        page.write_text(new, encoding="utf-8", newline="")
        print("stamped", page.name)

for asset, stamp in stamps.items():
    print(asset, "->", stamp)

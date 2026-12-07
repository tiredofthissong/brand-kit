"""Rebuild kit.json, the file list the kit's home page (index.html) reads.
Run from the repo root after you add, move or remove a file:
    python3 tools/build_manifest.py
"""
import json, pathlib
ROOT = pathlib.Path(__file__).resolve().parent.parent
DOCS = [("readme", "README", "README.md"), ("agents", "AGENTS", "AGENTS.md"),
        ("brand", "Brand", "brand/BRAND.md"), ("ui", "UI rules", "guides/UI-RULES.md"),
        ("build", "Site build", "guides/SITE-BUILD.md"), ("checklist", "Checklist", "guides/CHECKLIST.md"),
        ("changelog", "Changelog", "CHANGELOG.md")]
SKIP = {".git", ".wrangler", "node_modules"}
files = sorted(str(p.relative_to(ROOT)) for p in ROOT.rglob("*")
               if p.is_file() and not (set(p.relative_to(ROOT).parts) & SKIP) and p.name != ".DS_Store")
out = {"docs": [{"id": i, "name": n, "path": p} for i, n, p in DOCS], "files": files}
(ROOT / "kit.json").write_text(json.dumps(out, indent=2) + "\n")
print(len(files), "files listed in kit.json")

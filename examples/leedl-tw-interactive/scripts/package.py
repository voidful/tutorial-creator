#!/usr/bin/env python3
from __future__ import annotations

import zipfile
from pathlib import Path

root = Path(__file__).resolve().parents[1]
archive = root.parent / "leedl-tw-interactive.zip"
exclude_dirs = {".git", ".venv", "__pycache__", "node_modules"}
exclude_files = {".DS_Store"}
with zipfile.ZipFile(archive, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=9) as zf:
    for path in sorted(root.rglob("*")):
        rel = path.relative_to(root)
        if any(part in exclude_dirs for part in rel.parts):
            continue
        if path.name in exclude_files or not path.is_file():
            continue
        zf.write(path, Path(root.name) / rel)
print(archive)

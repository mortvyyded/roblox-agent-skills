#!/usr/bin/env python3
"""Regenerate manifest.json for the Roblox Agent Skills release candidate.
Run from anywhere: python tools/build_manifest.py
"""
from __future__ import annotations

import hashlib
import json
import os
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
VERSION = "1.0.0-rc.3"
CORE = [
    "roblox-verification", "roblox-studio-workflow", "roblox-luau-architecture",
    "roblox-datastore-trust", "roblox-ui-input", "roblox-performance",
    "roblox-game-feel", "roblox-world-design",
]
EXTENSIONS = [
    "roblox-vfx", "roblox-audio", "roblox-animation", "roblox-cutscenes",
    "roblox-npc-ai", "roblox-movement", "roblox-economy", "roblox-reference-analysis",
]
MIXED = {"roblox-verification", "roblox-studio-workflow", "roblox-ui-input",
         "roblox-performance", "roblox-audio", "roblox-game-feel"}
APACHE_ONLY = {"roblox-verification", "roblox-studio-workflow"}
TRIPLE = {"roblox-ui-input", "roblox-performance", "roblox-audio", "roblox-game-feel"}
EXCLUDED_DIRS = {".git", "__pycache__"}


def public_files() -> list[Path]:
    files: list[Path] = []
    for dirpath, dirnames, filenames in os.walk(ROOT):
        dirnames[:] = sorted(d for d in dirnames if d not in EXCLUDED_DIRS)
        for name in sorted(filenames):
            p = Path(dirpath) / name
            rel = p.relative_to(ROOT)
            if ".git" in rel.parts or "__pycache__" in rel.parts or not p.is_file():
                continue
            files.append(p)
    return sorted(files, key=lambda p: p.relative_to(ROOT).as_posix())


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def description_of(text: str) -> str:
    end = text.find("\n---\n", 4)
    head = text[4:end]
    for line in head.splitlines():
        if line.startswith("description:"):
            v = line.split(":", 1)[1].strip()
            return v[1:-1] if v.startswith('"') and v.endswith('"') else v
    raise ValueError("no description")


def main() -> None:
    skills = []
    for name in CORE + EXTENSIONS:
        p = ROOT / "skills" / name / "SKILL.md"
        text = p.read_text(encoding="utf-8")
        refs = sorted(q.relative_to(p.parent).as_posix() for q in (p.parent / "references").glob("*.md")) if (p.parent / "references").exists() else []
        if name in APACHE_ONLY:
            upstream = ["Apache-2.0"]
        elif name in TRIPLE:
            upstream = ["GPL-3.0-only", "MIT", "Apache-2.0"]
        else:
            upstream = ["GPL-3.0-only"]
        license_files = ["LICENSE", "NOTICE.md"]
        lic_dir = p.parent / "LICENSES"
        if lic_dir.exists():
            license_files += sorted(q.relative_to(p.parent).as_posix() for q in lic_dir.rglob("*") if q.is_file())
        skills.append({
            "name": name,
            "path": f"skills/{name}",
            "set": "core" if name in CORE else "extension",
            "license": "GPL-3.0-only",
            "upstream_licenses": upstream,
            "mixed": name in MIXED,
            "description": description_of(text),
            "description_chars": len(description_of(text)),
            "lines": len(text.splitlines()),
            "bytes": p.stat().st_size,
            "sha256_skill_md": sha256(p),
            "references": refs,
            "license_files": license_files,
        })
    files = []
    for p in public_files():
        rel = p.relative_to(ROOT).as_posix()
        if rel == "manifest.json" or rel.endswith(".zip") or rel.endswith(".sha256"):
            continue
        files.append({"path": rel, "bytes": p.stat().st_size, "sha256": sha256(p)})
    manifest = {
        "name": "roblox-agent-skills",
        "version": VERSION,
        "status": "publication-candidate",
        "repository": "https://github.com/mortvyyded/roblox-agent-skills",
        "created": "2026-12-15",
        "license": "GPL-3.0-only",
        "spec": "Agent Skills (SKILL.md with YAML frontmatter)",
        "counts": {"total": 16, "core": 8, "extension": 8, "mixed_license": len(MIXED)},
        "limits": {"description_max_chars": 500, "skill_md_max_lines": 200, "skill_md_max_bytes": 8192},
        "skills": skills,
        "files": files,
        "excluded": [
            "private internal-project skills and text",
            "internal source code, data schemas, private documentation",
            "personal paths, session logs, experimental patches",
            "release archives and model benchmark results",
        ],
    }
    with (ROOT / "manifest.json").open("w", encoding="utf-8", newline="\r\n") as handle:
        handle.write(json.dumps(manifest, indent=2, ensure_ascii=False) + "\n")
    print(f"wrote manifest.json: {len(skills)} skills, {len(files)} files")


if __name__ == "__main__":
    main()

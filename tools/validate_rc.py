#!/usr/bin/env python3
"""Static validation for the Roblox Agent Skills release candidate.

No network access, no model calls. Checks frontmatter, names, sizes, links,
per-skill autonomy, license-gate evidence, provenance, duplicates, private
material and static activation scenarios.
"""
from __future__ import annotations

import hashlib
import json
import os
import re
import shutil
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILLS = ROOT / "skills"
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
TRIPLE = {"roblox-ui-input", "roblox-performance", "roblox-audio", "roblox-game-feel"}
UPSTREAM = {}
for _n in CORE + EXTENSIONS:
    if _n in {"roblox-verification", "roblox-studio-workflow"}:
        UPSTREAM[_n] = ["Apache-2.0"]
    elif _n in TRIPLE:
        UPSTREAM[_n] = ["GPL-3.0-only", "MIT", "Apache-2.0"]
    else:
        UPSTREAM[_n] = ["GPL-3.0-only"]
ZERO = "ZeroScript-Free"
BRAIN = "roblox-brain"
AWESOME = "awesome-gamedev-agent-skills"
NOTICE_SOURCES = {
    "roblox-verification": [AWESOME],
    "roblox-studio-workflow": [AWESOME],
    "roblox-luau-architecture": [ZERO],
    "roblox-datastore-trust": [ZERO],
    "roblox-ui-input": [ZERO, BRAIN, AWESOME],
    "roblox-performance": [ZERO, BRAIN, AWESOME],
    "roblox-game-feel": [ZERO, BRAIN, AWESOME],
    "roblox-world-design": [ZERO],
    "roblox-vfx": [ZERO],
    "roblox-audio": [ZERO, BRAIN, AWESOME],
    "roblox-animation": [ZERO],
    "roblox-cutscenes": [ZERO],
    "roblox-npc-ai": [ZERO],
    "roblox-movement": [ZERO],
    "roblox-economy": [ZERO],
    "roblox-reference-analysis": [ZERO],
}
CANONICAL_URLS = [
    "https://github.com/sebattfg/ZeroScript-Free",
    "https://github.com/TabooHarmony/roblox-brain",
    "https://github.com/gamedev-skills/awesome-gamedev-agent-skills",
]
FORBIDDEN_URLS = [
    "https://github.com/ZeroScript-Free/ZeroScript-Free",
    "https://github.com/AbhishekBarali/awesome-gamedev-agent-skills",
]
NAME_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
LINK_RE = re.compile(r"!?\[[^\]]*\]\(([^)\s]+)(?:\s+\"[^\"]*\")?\)")
SKILL_FORBIDDEN = [
    r"gunsmith", r"\bdsh\b", r"\bwincu\b", r"c:\\users",
    r"mr_di", r"my-test\.rbxl", r"devsandbox", r"remotes\.dev", r"agent bridge",
    r"appdata", r"mortvyyded", r"deepseek",
]
DOC_FORBIDDEN = [
    r"c:\\users", r"mr_di", r"my-test\.rbxl", r"devsandbox", r"remotes\.dev",
    r"appdata", r"deepseek", r"\bwincu\b", r"agent bridge", r"\bgunsmith\b",
]
STOPWORDS = set(
    "the and for with that this from into over under after before when where which what "
    "who why how not are was were will would should could can may might must have has had "
    "been being is it its as at by on in of to or if then than so such no nor too very just "
    "also more most only own same some any each few other their them they we you your our out "
    "up down off again further once here there all both".split()
)

errors: list[str] = []
warnings: list[str] = []
stats: dict[str, object] = {}
EXCLUDED_DIRS = {".git", "__pycache__"}


def public_files(root: Path) -> list[Path]:
    files: list[Path] = []
    for dirpath, dirnames, filenames in os.walk(root):
        dirnames[:] = sorted(d for d in dirnames if d not in EXCLUDED_DIRS)
        for name in sorted(filenames):
            p = Path(dirpath) / name
            rel = p.relative_to(root)
            if ".git" in rel.parts or "__pycache__" in rel.parts or not p.is_file():
                continue
            files.append(p)
    return sorted(files)


def fail(msg: str) -> None:
    errors.append(msg)


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def parse_frontmatter(text: str) -> tuple[dict[str, str], str]:
    if not text.startswith("---\n"):
        raise ValueError("frontmatter must start at byte 0 with ---")
    end = text.find("\n---\n", 4)
    if end == -1:
        raise ValueError("frontmatter closing --- not found")
    head = text[4:end]
    body = text[end + 5:]
    data: dict[str, str] = {}
    for line in head.splitlines():
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        if ":" not in line:
            raise ValueError(f"invalid frontmatter line: {line!r}")
        key, value = line.split(":", 1)
        key = key.strip()
        value = value.strip()
        if value.startswith('"') and value.endswith('"'):
            value = value[1:-1]
        elif value.startswith("'") and value.endswith("'"):
            value = value[1:-1]
        if key in data:
            raise ValueError(f"duplicate frontmatter key: {key}")
        data[key] = value
    return data, body


def local_links(md: Path) -> list[str]:
    text = md.read_text(encoding="utf-8")
    out = []
    for target in LINK_RE.findall(text):
        if re.match(r"^(https?://|mailto:|#)", target):
            continue
        out.append(target.split("#", 1)[0])
    return out


def check_links(skill_dir: Path, label: str) -> None:
    base = skill_dir.resolve()
    for md in sorted(skill_dir.rglob("*.md")):
        try:
            targets = local_links(md)
        except Exception as exc:  # noqa: BLE001
            fail(f"{label}: cannot parse {md.name}: {exc}")
            continue
        for target in targets:
            if target.startswith("/") or ":" in target.split("/")[0]:
                fail(f"{label}: absolute or URI link in {md.relative_to(skill_dir)}: {target}")
                continue
            resolved = (md.parent / target).resolve()
            try:
                resolved.relative_to(base)
            except ValueError:
                fail(f"{label}: link escapes skill directory in {md.relative_to(skill_dir)}: {target}")
                continue
            if not resolved.exists():
                fail(f"{label}: broken link in {md.relative_to(skill_dir)}: {target}")


def tokenize(text: str) -> set[str]:
    return {w for w in re.findall(r"[a-z0-9]+", text.lower())
            if len(w) >= 3 and w not in STOPWORDS}


def check_duplicates(descriptions: dict[str, str], bodies: dict[str, str]) -> None:
    # Exact long lines shared across skills.
    line_map: dict[str, set[str]] = {}
    for name, body in bodies.items():
        for raw in body.splitlines():
            norm = re.sub(r"\s+", " ", raw.strip().lower())
            norm = re.sub(r"[`*_]", "", norm)
            if len(norm) >= 60 and not norm.startswith("#"):
                line_map.setdefault(norm, set()).add(name)
    shared = {k: v for k, v in line_map.items() if len(v) > 1}
    if shared:
        for line, names in list(shared.items())[:10]:
            fail(f"duplicate long line in {sorted(names)}: {line[:100]}")
    # Word shingles similarity (8-word windows).
    def shingles(text: str) -> set[str]:
        words = re.sub(r"`[^`]*`", " ", text.lower())
        words = re.findall(r"[a-z0-9]+", words)
        return {" ".join(words[i:i + 8]) for i in range(max(0, len(words) - 7))}
    sh = {n: shingles(b) for n, b in bodies.items()}
    worst = 0.0
    worst_pair = ("", "")
    names = sorted(sh)
    for i, a in enumerate(names):
        for b in names[i + 1:]:
            inter = len(sh[a] & sh[b])
            union = len(sh[a] | sh[b])
            if union == 0:
                continue
            jac = inter / union
            if inter >= 12 and jac > 0.30:
                warnings.append(f"similarity {jac:.2f} between {a} and {b} ({inter} shared 8-word shingles)")
            if jac > worst:
                worst, worst_pair = jac, (a, b)
    stats["max_8word_jaccard"] = round(worst, 3)
    stats["max_8word_pair"] = list(worst_pair)
    if worst > 0.60:
        fail(f"excessive duplication between {worst_pair}: Jaccard {worst:.2f}")
    # Distinct descriptions.
    seen: dict[str, str] = {}
    for name, desc in descriptions.items():
        key = re.sub(r"\W+", " ", desc.lower()).strip()
        if key in seen:
            fail(f"identical description: {name} and {seen[key]}")
        seen[key] = name


def main() -> int:
    if not SKILLS.is_dir():
        print("missing skills/ directory")
        return 2
    present = sorted(p.name for p in SKILLS.iterdir() if p.is_dir())
    expected = sorted(CORE + EXTENSIONS)
    if present != expected:
        fail(f"skill set mismatch: expected {expected}, found {present}")

    # Root documentation and legal files.
    required = [
        "README.md", "CHANGELOG.md", "RELEASE_NOTES.md", "CONTRIBUTING.md", ".gitignore", ".gitattributes",
        "LICENSE", "THIRD_PARTY_NOTICES.md", "PROVENANCE.md",
        ".github/workflows/validate.yml",
        "docs/activation-map.md", "docs/compatibility.md", "docs/license-gate.md",
        "docs/publication.md", "docs/verification-report.md", "manifest.json",
        "tools/validate_rc.py", "tools/test_validator.py", "tools/build_manifest.py",
        "tools/activation-scenarios.json",
        "LICENSES/GPL-3.0-ZeroScript-Free.txt", "LICENSES/MIT-roblox-brain.txt",
        "LICENSES/Apache-2.0-awesome-gamedev-agent-skills.txt",
        "LICENSES/NOTICE-awesome-gamedev-agent-skills.txt",
    ]
    for rel in required:
        if not (ROOT / rel).is_file():
            fail(f"missing required file: {rel}")
    if (ROOT / "docs/review-report.md").exists():
        fail("superseded docs/review-report.md must not remain in the public tree")
    stray_archives = sorted(
        p.relative_to(ROOT).as_posix() for p in public_files(ROOT)
        if p.suffix in (".zip", ".sha256")
    )
    for rel in stray_archives:
        fail(f"release archive must not be part of the public tree: {rel}")
    ci_path = ROOT / ".github/workflows/validate.yml"
    gi_path = ROOT / ".gitignore"
    if ci_path.is_file():
        ci = ci_path.read_text(encoding="utf-8")
        for needle in ("tools/validate_rc.py", "tools/test_validator.py", "pull_request"):
            if needle not in ci:
                fail(f".github/workflows/validate.yml missing {needle}")
    if gi_path.is_file():
        gi = gi_path.read_text(encoding="utf-8")
        for needle in ("__pycache__/", "*.zip", "*.sha256"):
            if needle not in gi:
                fail(f".gitignore missing {needle}")
    ga_path = ROOT / ".gitattributes"
    if ga_path.is_file():
        ga_lines = [line.strip() for line in ga_path.read_text(encoding="utf-8").splitlines()]
        active = [line for line in ga_lines if line and not line.startswith("#")]
        if "* -text" not in active:
            fail(".gitattributes must contain '* -text' to preserve original bytes")
    if not (ROOT / "LICENSE").read_text(encoding="utf-8").startswith("                    GNU GENERAL PUBLIC LICENSE"):
        fail("root LICENSE does not look like the GPL-3.0 text")
    if (ROOT / "LICENSE").read_bytes() != (ROOT / "LICENSES/GPL-3.0-ZeroScript-Free.txt").read_bytes():
        fail("root LICENSE differs from the ZeroScript-Free GPL copy")

    descs: dict[str, str] = {}
    bodies: dict[str, str] = {}
    skill_info: dict[str, dict[str, object]] = {}

    for name in expected:
        sdir = SKILLS / name
        md = sdir / "SKILL.md"
        label = name
        if not md.is_file():
            fail(f"{label}: missing SKILL.md")
            continue
        raw = md.read_bytes()
        text = raw.decode("utf-8")
        lines = text.splitlines()
        n_lines = len(lines)
        if n_lines > 200:
            fail(f"{label}: SKILL.md has {n_lines} lines (>200)")
        if len(raw) > 8192:
            fail(f"{label}: SKILL.md is {len(raw)} bytes (>8192)")
        try:
            fm, body = parse_frontmatter(text)
        except ValueError as exc:
            fail(f"{label}: {exc}")
            continue
        allowed = {"name", "description", "license"}
        extra = set(fm) - allowed
        if extra:
            fail(f"{label}: unexpected frontmatter keys: {sorted(extra)}")
        if fm.get("name") != name:
            fail(f"{label}: frontmatter name {fm.get('name')!r} != directory {name!r}")
        if not NAME_RE.match(name) or len(name) > 64:
            fail(f"{label}: invalid Agent Skills name")
        desc = fm.get("description", "")
        if not desc:
            fail(f"{label}: missing description")
        if len(desc) > 500:
            fail(f"{label}: description is {len(desc)} chars (>500)")
        if "\n" in desc:
            fail(f"{label}: description is not one line")
        if fm.get("license") != "GPL-3.0-only":
            fail(f"{label}: license {fm.get('license')!r} != GPL-3.0-only")
        if not re.search(r"^# \S", body, re.M):
            fail(f"{label}: missing top-level heading")
        if "## " not in body:
            fail(f"{label}: missing section headings")
        descs[name] = desc
        bodies[name] = body

        # Links and references.
        check_links(sdir, label)
        for md_ref in sorted(sdir.rglob("*.md")):
            if md_ref == md:
                continue
            rel = md_ref.relative_to(sdir).as_posix()
            if rel in ("NOTICE.md",) or rel.startswith("LICENSES/"):
                continue
            if not rel.startswith("references/"):
                fail(f"{label}: unexpected markdown file outside references/: {rel}")
                continue
            if rel not in body and md_ref.name not in body:
                fail(f"{label}: orphan reference not linked from SKILL.md: {rel}")
        # Autonomy under copy of the skill alone.
        with tempfile.TemporaryDirectory() as tmp:
            copy_dir = Path(tmp) / name
            shutil.copytree(sdir, copy_dir)
            base = copy_dir.resolve()
            for md2 in copy_dir.rglob("*.md"):
                for target in local_links(md2):
                    resolved = (md2.parent / target).resolve()
                    try:
                        resolved.relative_to(base)
                    except ValueError:
                        fail(f"{label}: copied-alone link escapes skill directory: {target}")
                    else:
                        if not resolved.exists():
                            fail(f"{label}: copied-alone broken link: {target}")
            # no dependency on package-root files referenced by path
            for md2 in copy_dir.rglob("*.md"):
                for target in local_links(md2):
                    if target.startswith(("docs/", "tools/")) or target in ("README.md", "manifest.json", "CHANGELOG.md"):
                        fail(f"{label}: skill links to package-level file: {target}")

        # License gate evidence.
        lic = sdir / "LICENSE"
        notice = sdir / "NOTICE.md"
        if not lic.is_file() or lic.read_bytes() != (ROOT / "LICENSE").read_bytes():
            fail(f"{label}: skill LICENSE missing or not GPL-3.0 text")
        if not notice.is_file():
            fail(f"{label}: missing NOTICE.md")
        else:
            nt = notice.read_text(encoding="utf-8")
            if "GPL-3.0-only" not in nt or "Upstream basis" not in nt:
                fail(f"{label}: NOTICE.md lacks license/upstream basis")
            project_urls = {ZERO: CANONICAL_URLS[0], BRAIN: CANONICAL_URLS[1], AWESOME: CANONICAL_URLS[2]}
            for proj, url in project_urls.items():
                if proj in NOTICE_SOURCES[name]:
                    if url not in nt:
                        fail(f"{label}: NOTICE.md missing canonical source URL for {proj}")
                elif proj in nt:
                    fail(f"{label}: NOTICE.md mentions {proj} although it is not a source of this skill")
            for url in FORBIDDEN_URLS:
                if url in nt:
                    fail(f"{label}: NOTICE.md uses non-canonical upstream URL {url}")
        expected_lf = ["LICENSE", "NOTICE.md"]
        if name in MIXED:
            expected_lf += [
                "LICENSES/Apache-2.0-awesome-gamedev-agent-skills.txt",
                "LICENSES/NOTICE-awesome-gamedev-agent-skills.txt",
            ]
        if name in TRIPLE:
            expected_lf += ["LICENSES/MIT-roblox-brain.txt"]
        actual_lf = ["LICENSE", "NOTICE.md"] + sorted(
            q.relative_to(sdir).as_posix() for q in (sdir / "LICENSES").rglob("*") if q.is_file()
        ) if (sdir / "LICENSES").exists() else ["LICENSE", "NOTICE.md"]
        if actual_lf != ["LICENSE", "NOTICE.md"] + sorted(expected_lf[2:]):
            fail(f"{label}: license file inventory mismatch: expected {sorted(expected_lf)}, found {actual_lf}")
        if name in MIXED:
            if "not clean-room" not in nt.lower() and "not clean-room" not in body.lower():
                fail(f"{label}: mixed skill must state that it is not clean-room")
            ldir = sdir / "LICENSES"
            lic_files = [
                ("Apache-2.0-awesome-gamedev-agent-skills.txt", "LICENSES/Apache-2.0-awesome-gamedev-agent-skills.txt"),
                ("NOTICE-awesome-gamedev-agent-skills.txt", "LICENSES/NOTICE-awesome-gamedev-agent-skills.txt"),
            ]
            if name in TRIPLE:
                lic_files.insert(0, ("MIT-roblox-brain.txt", "LICENSES/MIT-roblox-brain.txt"))
            for fn, rootfn in lic_files:
                f = ldir / fn
                if not f.is_file():
                    fail(f"{label}: missing mixed-license file LICENSES/{fn}")
                elif f.read_bytes() != (ROOT / rootfn).read_bytes():
                    fail(f"{label}: LICENSES/{fn} differs from package copy")
            for needle in (("Apache-2.0", "MIT") if name in TRIPLE else ("Apache-2.0",)):
                if needle not in nt and needle not in body:
                    fail(f"{label}: mixed attribution does not mention {needle}")
        else:
            if (sdir / "LICENSES").exists():
                fail(f"{label}: non-mixed skill unexpectedly has LICENSES/")
            if "not clean-room" in body.lower():
                fail(f"{label}: GPL-only skill should not be labelled mixed")

        # Private material scan inside skills.
        for f in sorted(sdir.rglob("*")):
            if f.is_file():
                if f.suffix not in (".md", ".json", ".txt", ""):
                    fail(f"{label}: unexpected file type in skill: {f.relative_to(sdir)}")
                content = f.read_text(encoding="utf-8", errors="replace")
                low = content.lower()
                for pat in SKILL_FORBIDDEN:
                    if re.search(pat, low):
                        fail(f"{label}: forbidden private/internal term {pat!r} in {f.relative_to(sdir)}")
                for url in FORBIDDEN_URLS:
                    if url.lower() in low:
                        fail(f"{label}: non-canonical upstream URL in {f.relative_to(sdir)}: {url}")

        skill_info[name] = {
            "description_chars": len(desc),
            "lines": n_lines,
            "bytes": len(raw),
            "sha256": hashlib.sha256(raw).hexdigest(),
            "set": "core" if name in CORE else "extension",
            "references": sorted(p.relative_to(sdir).as_posix() for p in (sdir / "references").glob("*.md")) if (sdir / "references").exists() else [],
        }

    # Package docs must not leak private paths / internal tooling.
    for f in public_files(ROOT):
        if f.suffix not in (".md", ".json", ".py", ".txt"):
            continue
        rel = f.relative_to(ROOT).as_posix()
        if rel.startswith("tools/") or rel.startswith("LICENSES/") or rel.startswith("backup/"):
            continue
        low = f.read_text(encoding="utf-8", errors="replace").lower()
        for pat in DOC_FORBIDDEN:
            if re.search(pat, low):
                fail(f"forbidden private/internal term {pat!r} in {rel}")
        for url in FORBIDDEN_URLS:
            if url.lower() in low:
                fail(f"non-canonical upstream URL in {rel}: {url}")

    # Docs must state gate results and provenance anchors.
    gate = (ROOT / "docs/license-gate.md").read_text(encoding="utf-8") if (ROOT / "docs/license-gate.md").exists() else ""
    for name in expected:
        if f"`{name}`" not in gate:
            fail(f"docs/license-gate.md missing skill {name}")
    if "not clean-room" not in gate.lower():
        fail("docs/license-gate.md lacks the verification not-clean-room note")
    prov = (ROOT / "PROVENANCE.md").read_text(encoding="utf-8") if (ROOT / "PROVENANCE.md").exists() else ""
    for needle in ("ceee4aaa5004502e2a51d78b3c33bba44d84742b", "93d39af1870675611f2542b4aa417cd42b2314a0", "v1.9.2"):
        if needle not in prov:
            fail(f"PROVENANCE.md missing upstream anchor {needle}")
    tp = (ROOT / "THIRD_PARTY_NOTICES.md").read_text(encoding="utf-8") if (ROOT / "THIRD_PARTY_NOTICES.md").exists() else ""
    for needle in ("ZeroScript-Free", "roblox-brain", "awesome-gamedev-agent-skills", "NOTICE"):
        if needle not in tp:
            fail(f"THIRD_PARTY_NOTICES.md missing {needle}")
    readme = (ROOT / "README.md").read_text(encoding="utf-8") if (ROOT / "README.md").exists() else ""
    for needle in ("Individual skill", "Core set", "Full set", "GPL-3.0-only", "Pre-release"):
        if needle not in readme:
            fail(f"README.md missing installation/license section: {needle}")
    if re.search(r"\bstaging\b", readme, re.I):
        fail("README.md contains local-staging wording")
    if not re.search(r"static only", readme, re.I):
        fail("README.md must state its static-only validation scope")

    check_duplicates(descs, bodies)

    # Static activation scenarios.
    scen_path = ROOT / "tools/activation-scenarios.json"
    if scen_path.exists() and len(descs) == len(expected):
        data = json.loads(scen_path.read_text(encoding="utf-8"))
        scenarios = data["scenarios"]
        positives = {s["expected"] for s in scenarios if s["type"] == "positive" and s["expected"]}
        missing_pos = set(expected) - positives
        if missing_pos:
            fail(f"no positive activation scenario for: {sorted(missing_pos)}")
        token_sets = {n: tokenize(d) for n, d in descs.items()}
        act_stats = {"passed": 0, "failed": 0, "cases": []}
        for sc in scenarios:
            prompt_tokens = tokenize(sc["prompt"])
            scores = {n: len(prompt_tokens & tok) for n, tok in token_sets.items()}
            ranked = sorted(scores.items(), key=lambda kv: (-kv[1], kv[0]))
            top_name, top_score = ranked[0]
            ok = True
            detail = ""
            if sc["expected"] is None:
                if top_score > 1:
                    ok = False
                    detail = f"out-of-domain prompt matched {top_name}:{top_score}"
            elif sc["type"] == "positive":
                exp = sc["expected"]
                if scores.get(exp, 0) == 0 or top_name != exp or top_score == scores[ranked[1][0]]:
                    ok = False
                    detail = f"expected {exp}:{scores.get(exp, 0)}, top {top_name}:{top_score}, second {ranked[1][0]}:{ranked[1][1]}"
                if sc.get("not_expected") and scores[exp] <= scores.get(sc["not_expected"], 0):
                    ok = False
                    detail += f"; expected not above {sc['not_expected']}"
            else:  # routing
                exp = sc["expected"]
                ne = sc.get("not_expected")
                if top_name != exp or top_score == 0:
                    ok = False
                    detail = f"expected top {exp}, got {top_name}:{top_score}; {exp}:{scores.get(exp, 0)}"
                elif ne and scores[exp] <= scores.get(ne, 0):
                    ok = False
                    detail = f"{exp}:{scores[exp]} not above {ne}:{scores.get(ne, 0)}"
            if ok:
                act_stats["passed"] += 1
            else:
                act_stats["failed"] += 1
                fail(f"activation scenario {sc['id']}: {detail}")
            act_stats["cases"].append({"id": sc["id"], "type": sc["type"], "expected": sc["expected"], "top": top_name, "score": top_score})
        stats["activation"] = {"passed": act_stats["passed"], "failed": act_stats["failed"], "total": len(scenarios)}
        stats["activation_scores"] = act_stats["cases"]
        if act_stats["passed"] != len(scenarios):
            pass

    # Manifest checks: every per-skill field and the package-level file table.
    man_path = ROOT / "manifest.json"
    if man_path.exists():
        man = json.loads(man_path.read_text(encoding="utf-8"))
        if man.get("name") != "roblox-agent-skills" or man.get("version") != VERSION:
            fail("manifest name/version mismatch")
        if man.get("license") != "GPL-3.0-only":
            fail("manifest license must be GPL-3.0-only")
        if man.get("status") != "publication-candidate":
            fail("manifest status mismatch")
        if man.get("repository") != "https://github.com/mortvyyded/roblox-agent-skills":
            fail("manifest repository mismatch")
        if man.get("counts") != {"total": 16, "core": 8, "extension": 8, "mixed_license": 6}:
            fail(f"manifest counts mismatch: {man.get('counts')}")
        if man.get("limits") != {"description_max_chars": 500, "skill_md_max_lines": 200, "skill_md_max_bytes": 8192}:
            fail(f"manifest limits mismatch: {man.get('limits')}")
        if not isinstance(man.get("excluded"), list) or not man.get("excluded"):
            fail("manifest excluded list is missing or empty")
        msl = man.get("skills", [])
        if not isinstance(msl, list):
            fail("manifest skills is not a list")
            msl = []
        mskills = {}
        for s in msl:
            n = s.get("name") if isinstance(s, dict) else None
            if n in mskills:
                fail(f"manifest lists skill {n} twice")
            mskills[n] = s
        if sorted(mskills) != expected:
            fail(f"manifest skills list mismatch: {sorted(mskills)}")
        for name in expected:
            s = mskills.get(name, {})
            info = skill_info.get(name, {})
            sdir = ROOT / "skills" / name
            refs = sorted(q.relative_to(sdir).as_posix() for q in (sdir / "references").glob("*.md")) if (sdir / "references").exists() else []
            actual_lf = ["LICENSE", "NOTICE.md"] + sorted(
                q.relative_to(sdir).as_posix() for q in (sdir / "LICENSES").rglob("*") if q.is_file()
            ) if (sdir / "LICENSES").exists() else ["LICENSE", "NOTICE.md"]
            expected_fields = {
                "path": f"skills/{name}",
                "set": info.get("set"),
                "license": "GPL-3.0-only",
                "upstream_licenses": UPSTREAM[name],
                "mixed": name in MIXED,
                "description": descs.get(name),
                "description_chars": info.get("description_chars"),
                "lines": info.get("lines"),
                "bytes": info.get("bytes"),
                "sha256_skill_md": info.get("sha256"),
                "references": refs,
                "license_files": actual_lf,
            }
            for field, want in expected_fields.items():
                got = s.get(field)
                if field == "sha256_skill_md":
                    if got != want:
                        fail(f"manifest {field} mismatch for {name}; regenerate manifest")
                elif got != want:
                    fail(f"manifest {field} mismatch for {name}: expected {want!r}, got {got!r}")
        flist = man.get("files", [])
        if not isinstance(flist, list):
            fail("manifest files is not a list")
            flist = []
        listed = {}
        for f in flist:
            rel = f.get("path")
            if rel in listed:
                fail(f"manifest lists file {rel} twice")
            listed[rel] = f
        actual = {}
        for f in public_files(ROOT):
            rel = f.relative_to(ROOT).as_posix()
            if rel == "manifest.json" or rel.endswith(".zip") or rel.endswith(".sha256"):
                continue
            actual[rel] = f
        if set(listed) != set(actual):
            fail(f"manifest file list mismatch: missing {sorted(set(actual) - set(listed))[:5]}, extra {sorted(set(listed) - set(actual))[:5]}")
        for rel, f in actual.items():
            if rel not in listed:
                continue
            entry = listed[rel]
            if entry.get("bytes") != f.stat().st_size:
                fail(f"manifest bytes mismatch for {rel}; regenerate manifest")
            if entry.get("sha256") != sha256(f):
                fail(f"manifest hash mismatch for {rel}; regenerate manifest")
        stats["manifest_skills"] = len(mskills)

    stats["skills"] = skill_info
    stats["errors"] = len(errors)
    stats["warnings"] = warnings
    stats["error_list"] = errors
    print(json.dumps({"ok": not errors, **stats}, indent=2, ensure_ascii=False))
    if errors:
        print("\nFAILURES:", file=sys.stderr)
        for e in errors:
            print(f" - {e}", file=sys.stderr)
        return 1
    print(f"\nPASS: {len(expected)} skills, {stats.get('activation', {}).get('total', 0)} static activation scenarios, 0 errors.")
    return 0


if __name__ == "__main__":
    sys.exit(main())

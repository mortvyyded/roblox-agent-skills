#!/usr/bin/env python3
"""Offline regression tests for validate_rc.py.

Each case copies the package into a temporary directory, mutates one thing and
expects the validator to fail with a diagnostic that names the mismatch. No
network, no model calls, and nothing is left in the staging directory.
Run from anywhere: python tools/test_validator.py
"""
from __future__ import annotations

import json
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
AUDIO = "skills/roblox-audio"
DATASTORE = "skills/roblox-datastore-trust"


def copy_package(dst: Path) -> None:
    def ignore(_dir: str, names: list[str]) -> set[str]:
        return {
            n for n in names
            if n == ".git" or n == "__pycache__" or n.endswith((".zip", ".sha256"))
        }

    shutil.copytree(ROOT, dst, ignore=ignore)


def run_validator(root: Path) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        [sys.executable, str(root / "tools" / "validate_rc.py")],
        capture_output=True,
        text=True,
        timeout=120,
    )


def run_build_manifest(root: Path) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        [sys.executable, str(root / "tools" / "build_manifest.py")],
        capture_output=True,
        text=True,
        timeout=120,
    )


def run_git(cwd: Path, *args: str) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        ["git", *args],
        cwd=cwd,
        capture_output=True,
        text=True,
        timeout=120,
    )


def mutate_manifest(root: Path, fn) -> None:
    path = root / "manifest.json"
    data = json.loads(path.read_text(encoding="utf-8"))
    fn(data)
    path.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


def manifest_case(fn):
    return lambda root: mutate_manifest(root, fn)


def skill(data: dict, name: str) -> dict:
    return next(s for s in data["skills"] if s["name"] == name)


def set_field(name: str, field: str, value):
    def apply(data: dict) -> None:
        skill(data, name)[field] = value

    return apply


def append_field(name: str, field: str, value):
    def apply(data: dict) -> None:
        skill(data, name)[field].append(value)

    return apply


def mutate_file(root: Path, rel: str, fn) -> None:
    path = root / rel
    text = fn(path.read_text(encoding="utf-8"))
    path.write_bytes(text.encode("utf-8"))


def append_line(root: Path, rel: str, line: str) -> None:
    mutate_file(root, rel, lambda t: t + line)


def delete_file(root: Path, rel: str) -> None:
    (root / rel).unlink()


def add_git_metadata(root: Path) -> None:
    git_dir = root / ".git"
    (git_dir / "objects").mkdir(parents=True, exist_ok=True)
    (git_dir / "HEAD").write_text("ref: refs/heads/main\n", encoding="utf-8")
    (git_dir / "config").write_text("[core]\n\trepositoryformatversion = 0\n", encoding="utf-8")
    (git_dir / "objects" / "temp.zip").write_bytes(b"not a public file\n")
    (git_dir / "README.md").write_text("mr_di\n", encoding="utf-8")


def add_git_metadata_and_extra(root: Path) -> None:
    add_git_metadata(root)
    (root / "unexpected.txt").write_text("extra\n", encoding="utf-8")


def delete_manifest_file(data: dict) -> None:
    data["files"] = [f for f in data["files"] if f["path"] != "README.md"]


def add_manifest_file(data: dict) -> None:
    data["files"].append({"path": "ghost.txt", "bytes": 1, "sha256": "0" * 64})


def tamper_files_hash(data: dict) -> None:
    data["files"][0]["sha256"] = "0" * 64


def tamper_files_bytes(data: dict) -> None:
    data["files"][0]["bytes"] = data["files"][0]["bytes"] + 1


CASES = [
    ("manifest description", manifest_case(set_field("roblox-audio", "description", "wrong")), "manifest description mismatch", None),
    ("manifest description_chars", manifest_case(set_field("roblox-audio", "description_chars", 1)), "manifest description_chars mismatch", None),
    ("manifest lines", manifest_case(set_field("roblox-audio", "lines", 1)), "manifest lines mismatch", None),
    ("manifest bytes", manifest_case(set_field("roblox-audio", "bytes", 1)), "manifest bytes mismatch", None),
    ("manifest references", manifest_case(append_field("roblox-verification", "references", "references/missing.md")), "manifest references mismatch", None),
    ("manifest license_files", manifest_case(append_field("roblox-audio", "license_files", "LICENSES/extra.txt")), "manifest license_files mismatch", None),
    ("manifest upstream_licenses", manifest_case(append_field("roblox-audio", "upstream_licenses", "MIT")), "manifest upstream_licenses mismatch", None),
    ("manifest mixed", manifest_case(set_field("roblox-audio", "mixed", False)), "manifest mixed mismatch", None),
    ("manifest set", manifest_case(set_field("roblox-audio", "set", "core")), "manifest set mismatch", None),
    ("manifest sha256_skill_md", manifest_case(set_field("roblox-audio", "sha256_skill_md", "0" * 64)), "manifest sha256_skill_md mismatch", None),
    ("manifest file hash", manifest_case(tamper_files_hash), "manifest hash mismatch", None),
    ("manifest file bytes", manifest_case(tamper_files_bytes), "manifest bytes mismatch", None),
    ("manifest missing file entry", manifest_case(delete_manifest_file), "manifest file list mismatch", None),
    ("manifest extra file entry", manifest_case(add_manifest_file), "manifest file list mismatch", None),
    ("extra skill file not in manifest", None, "manifest file list mismatch", lambda r: (r / "skills/roblox-audio/notes.txt").write_text("extra\n", encoding="utf-8")),
    ("missing reference listed in manifest", None, "manifest file list mismatch", lambda r: delete_file(r, "skills/roblox-verification/references/evidence-and-reporting.md")),
    ("extra license file", None, "license file inventory mismatch", lambda r: (r / "skills/roblox-audio/LICENSES/extra.txt").write_text("x\n", encoding="utf-8")),
    ("wrong notice source", None, "mentions roblox-brain", lambda r: append_line(r, DATASTORE + "/NOTICE.md", "\nroblox-brain\n")),
    ("non-canonical url", None, "non-canonical upstream URL", lambda r: mutate_file(r, "THIRD_PARTY_NOTICES.md", lambda t: t.replace("https://github.com/sebattfg/ZeroScript-Free", "https://github.com/ZeroScript-Free/ZeroScript-Free", 1))),
    ("private term in skill", None, "forbidden private/internal term", lambda r: append_line(r, AUDIO + "/SKILL.md", "\nGunsmith\n")),
    ("link escaping skill", None, "link escapes skill directory", lambda r: append_line(r, AUDIO + "/SKILL.md", "\nSee [root](../../README.md).\n")),
    ("description too long", None, "description is", lambda r: mutate_file(r, "skills/roblox-studio-workflow/SKILL.md", lambda t: t.replace("description: ", "description: " + "x" * 500, 1))),
    ("missing .gitattributes", None, "missing required file: .gitattributes", lambda r: (r / ".gitattributes").unlink()),
    ("invalid .gitattributes", None, ".gitattributes must contain '* -text'", lambda r: mutate_file(r, ".gitattributes", lambda t: "* text=auto\n")),
    ("extra file alongside .git metadata", None, "manifest file list mismatch", add_git_metadata_and_extra),
]


def check_git_metadata_ignored() -> list[str]:
    failures: list[str] = []
    with tempfile.TemporaryDirectory() as tmp:
        work = Path(tmp) / "pkg"
        copy_package(work)
        before = (work / "manifest.json").read_bytes()
        add_git_metadata(work)
        res = run_validator(work)
        if res.returncode != 0:
            return [f"git metadata: validator failed: {res.stderr[:500]}"]
        res = run_build_manifest(work)
        if res.returncode != 0:
            return [f"git metadata: build_manifest failed: {res.stderr[:500]}"]
        if (work / "manifest.json").read_bytes() != before:
            failures.append("git metadata: build_manifest changed manifest.json")
        data = json.loads((work / "manifest.json").read_text(encoding="utf-8"))
        paths = [f["path"] for f in data["files"]]
        if any(".git" in path.split("/") for path in paths):
            failures.append("git metadata: manifest includes .git paths")
        if ".gitattributes" not in paths:
            failures.append("git metadata: manifest missing .gitattributes")
        if ".github/workflows/validate.yml" not in paths or ".gitignore" not in paths:
            failures.append("git metadata: public dotfiles were excluded from manifest")
        res = run_validator(work)
        if res.returncode != 0:
            failures.append(f"git metadata: validator failed after rebuild: {res.stderr[:500]}")
    return failures


def check_git_clones_preserve_bytes() -> list[str]:
    if shutil.which("git") is None:
        return ["git integration: git executable not found"]
    failures: list[str] = []
    with tempfile.TemporaryDirectory() as tmp:
        origin = Path(tmp) / "origin"
        copy_package(origin)
        steps = [
            ("init", ["init", "-q"]),
            ("config email", ["config", "user.email", "test@example.com"]),
            ("config name", ["config", "user.name", "Regression Test"]),
            ("config autocrlf", ["config", "core.autocrlf", "true"]),
            ("add", ["add", "-A"]),
            ("commit", ["commit", "-q", "-m", "initial"]),
        ]
        for label, args in steps:
            res = run_git(origin, *args)
            if res.returncode != 0:
                failures.append(f"git integration: {label} failed: {res.stderr[:500]}")
                return failures
        res = run_validator(origin)
        if res.returncode != 0:
            failures.append(f"git integration: validator failed after initial commit: {res.stderr[:500]}")
        expected = {
            p.relative_to(origin).as_posix(): p.read_bytes()
            for p in origin.rglob("*")
            if p.is_file()
            and ".git" not in p.relative_to(origin).parts
            and "__pycache__" not in p.relative_to(origin).parts
        }
        for value in ("false", "true"):
            clone = Path(tmp) / f"clone-{value}"
            res = run_git(tmp, "clone", "-q", "-c", f"core.autocrlf={value}", str(origin), str(clone))
            if res.returncode != 0:
                failures.append(f"git integration: clone autocrlf={value} failed: {res.stderr[:500]}")
                continue
            res = run_validator(clone)
            if res.returncode != 0:
                failures.append(f"git integration: validator failed in clone autocrlf={value}: {res.stderr[:500]}")
            actual = {
                p.relative_to(clone).as_posix(): p.read_bytes()
                for p in clone.rglob("*")
                if p.is_file()
                and ".git" not in p.relative_to(clone).parts
                and "__pycache__" not in p.relative_to(clone).parts
            }
            if set(actual) != set(expected):
                failures.append(f"git integration: file list differs in clone autocrlf={value}")
            else:
                changed = [rel for rel in sorted(expected) if actual[rel] != expected[rel]]
                if changed:
                    failures.append(f"git integration: bytes changed in clone autocrlf={value}: {changed[:5]}")
            res = run_git(clone, "status", "--porcelain")
            if res.returncode != 0 or res.stdout.strip():
                failures.append(f"git integration: clone autocrlf={value} is not clean: {res.stdout[:200]}")
    return failures


def main() -> int:
    failures = []
    passed = 0
    with tempfile.TemporaryDirectory() as tmp:
        base = Path(tmp) / "baseline"
        copy_package(base)
        res = run_validator(base)
        if res.returncode != 0:
            print("baseline failed:\n" + res.stdout + res.stderr)
            return 1
        ga_lines = [line.strip() for line in (base / ".gitattributes").read_text(encoding="utf-8").splitlines()]
        if "* -text" not in ga_lines:
            print("baseline failed: .gitattributes does not contain '* -text'")
            return 1
        passed += 1
        print("PASS baseline package validates")
    for name, manifest_mut, expect, file_mut in CASES:
        with tempfile.TemporaryDirectory() as tmp:
            work = Path(tmp) / "pkg"
            copy_package(work)
            if manifest_mut is not None:
                manifest_mut(work)
            if file_mut is not None:
                file_mut(work)
            res = run_validator(work)
            if res.returncode == 0:
                failures.append(f"{name}: validator unexpectedly passed")
            elif expect not in res.stderr:
                failures.append(f"{name}: expected {expect!r} in stderr, got: {res.stderr[:500]}")
            else:
                passed += 1
                print(f"PASS rejected: {name}")
    extra_checks = [
        ("git metadata ignored by manifest and validator", check_git_metadata_ignored),
        ("clean git clones preserve bytes with core.autocrlf=false/true", check_git_clones_preserve_bytes),
    ]
    for name, check in extra_checks:
        check_failures = check()
        if check_failures:
            failures.extend(check_failures)
        else:
            passed += 1
            print(f"PASS regression: {name}")
    total = len(CASES) + 1 + len(extra_checks)
    if failures:
        print("\nFAILURES:")
        for f in failures:
            print(" - " + f)
        print(f"{passed}/{total} tests passed")
        return 1
    print(f"\nPASS: {total}/{total} offline validator tests")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

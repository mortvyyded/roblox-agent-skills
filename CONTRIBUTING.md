# Contributing

Thanks for improving Roblox Agent Skills. Keep changes focused and keep every skill usable on its own.

## Ground rules

- A skill lives in `skills/<name>/` with `SKILL.md` plus only the files it actually needs.
- `SKILL.md` frontmatter must contain `name`, `description` and `license: GPL-3.0-only`. `name` matches the directory; descriptions are plain text under 500 characters.
- Target at most 200 lines and 8 KB per `SKILL.md` (UTF-8 bytes). References are optional and live inside the skill directory; link them from `SKILL.md`.
- Use relative links that stay inside the skill directory. Do not depend on the repository root, another skill, a particular agent runtime, operating system or internal tool name.
- Host-specific commands belong in an optional adapter, not in universal skill text.
- Do not add unverified borrowings, private project material, personal paths, session logs or experimental patches.
- Only bring in material whose project, version or commit, source path and license are recorded. Preserve copyright, `NOTICE` and license texts. Mixed skills carry the upstream license files they actually use in `LICENSES/`; do not add irrelevant license files.

## Versioned files

When a skill changes, check whether its `NOTICE.md`, upstream provenance in `PROVENANCE.md`, `THIRD_PARTY_NOTICES.md` and `CHANGELOG.md` need an update. Upstream `LICENSE` and `NOTICE` texts must remain unmodified.

## Checks before a pull request

Run from the repository root with Python 3 (no third-party packages, network or model calls):

```text
python tools/build_manifest.py
python tools/validate_rc.py
python tools/test_validator.py
```

Commit the regenerated `manifest.json` together with the file changes. The validator checks frontmatter, sizes, links, autonomy, license evidence, provenance, duplication, private-material exclusions, static activation scenarios and every manifest field. Do not weaken a check to make a change pass; fix the content instead. If you add an activation scenario, keep the static scenario file deterministic and describe it as a routing regression, not a model benchmark.

## Pull request notes

State what changed, why, which sources and licenses are involved, and the validator plus regression-test result. Keep release archives (`.zip`, `.sha256`) out of the repository; they belong to a GitHub Release.

# Verification Report — Roblox Agent Skills 1.0.0-rc.3

**Status:** publication candidate (Pre-release). **Date:** 2026-12-15. **Validation scope:** static checks, offline validator regressions and deterministic activation scoring only.

## Scope delivered

- 16 English skills in `skills/`: 8 core and 8 extensions, each installable on its own.
- Per-skill `SKILL.md`, `LICENSE` (GPL-3.0-only), `NOTICE.md`; mixed skills also carry only their relevant upstream license texts in `LICENSES/`.
- Four references created only where needed: `evidence-and-reporting.md`, `place-and-source.md`, `blockout-review.md`, `animation-lifecycle.md`.
- Public package files: `README.md`, `CHANGELOG.md`, `RELEASE_NOTES.md`, `CONTRIBUTING.md`, `LICENSE`, `manifest.json`, `PROVENANCE.md`, `THIRD_PARTY_NOTICES.md`, `LICENSES/`, `.gitignore`, `.gitattributes`, `.github/workflows/validate.yml`, `docs/activation-map.md`, `docs/compatibility.md`, `docs/license-gate.md`, `docs/publication.md`, this report, `tools/validate_rc.py`, `tools/test_validator.py`, `tools/build_manifest.py` and `tools/activation-scenarios.json`.
- Nothing in a working game project was modified; no Git history was imported; no remote repository, push, publication, plugin installation, Studio session, GUI automation or model benchmark was performed.

## Changes in rc.3 (PUB-R01…R05)

- **PUB-R01 DataStore.** Removed the categorical claim that `IncrementAsync` returns only the updated value. The skill and compatibility doc now state that Roblox documentation pages conflict on whether `DataStoreKeyInfo` is also returned and that runtime behavior must be verified.
- **PUB-R02 DataStore metadata.** Clarified that metadata and `UserIds` must be passed explicitly when key info is absent, including when a new key is created, so existing annotations are not cleared and new ones are supplied. Fencing/lease checks and receipt durability remain required.
- **PUB-R03 Audio.** `SoundService.DefaultListenerLocation` now lists the valid values `Default`, `None`, `Character` and `Camera`; `World` was removed.
- **PUB-R04 Audio checklist.** The perceptual volume curve is consistently an optional design choice in both the main text and checklist.
- **PUB-R05 Animation.** The `Animator` must be located in `Workspace` before `LoadAnimation` is called, not merely somewhere in the DataModel.
- Other skill content was frozen; no new directions were added.

## Git integration fixes (GIT-R01, GIT-R02)

- **GIT-R01 Git metadata excluded.** `tools/build_manifest.py`, `tools/validate_rc.py` and `tools/test_validator.py` now prune `.git` metadata from public-tree traversal, manifest generation, public-tree checks and test package copies. `.github/`, `.gitignore` and `.gitattributes` remain public package files, and arbitrary non-Git extra files are still rejected.
- **GIT-R02 byte-preserving line endings.** Added `.gitattributes` with `* -text` so Git does not convert line endings. Original `LICENSE`/`NOTICE` texts and the global Git configuration were not changed.

## Publication-tree changes since rc.2

- README rewritten without local-staging wording and with explicit runtime-compatibility limits.
- Added `CONTRIBUTING.md`, `RELEASE_NOTES.md`, `.gitignore`, `.github/workflows/validate.yml`, `docs/publication.md` and this report; removed the superseded review report.
- Release archives are not part of the public tree; the rc.3 archive is built outside it and checked against the manifest.
- Updated provenance, notices, compatibility, license gate and changelog for rc.3. Upstream `LICENSE` and `NOTICE` texts are unchanged.

## License gate

| Group | Skills | License outcome |
|---|---|---|
| GPL-3.0-only derivative | 10 skills: `roblox-luau-architecture`, `roblox-datastore-trust`, `roblox-world-design`, `roblox-vfx`, `roblox-animation`, `roblox-cutscenes`, `roblox-npc-ai`, `roblox-movement`, `roblox-economy`, `roblox-reference-analysis` | Pass — derivative of ZeroScript-Free; not an independent clean-room source |
| Mixed, Apache-2.0 upstream | `roblox-verification`, `roblox-studio-workflow` | Pass — GPL-3.0-only combined; not clean-room; Apache-2.0 and NOTICE preserved |
| Mixed, GPL + MIT + Apache-2.0 upstream | `roblox-ui-input`, `roblox-performance`, `roblox-audio`, `roblox-game-feel` | Pass — GPL-3.0-only combined; not clean-room; MIT, Apache-2.0 and NOTICE preserved |

All 16 candidates pass the individual gate. `roblox-verification` is not CLEAN because it carries Apache-2.0 material and structure. `roblox-audio` and `roblox-game-feel` use only confirmed licensed sources; private internal-project wording was not paraphrased or treated as clean-room.

## Verification performed (static only)

- Frontmatter: valid YAML subset with required `name`, `description`, `license`; `license: GPL-3.0-only`; names match directory names and the Agent Skills pattern.
- Size: every `SKILL.md` is within 200 physical lines (`str.splitlines()`) and 8,192 UTF-8 bytes; descriptions are under 500 characters; exact per-file values are in `manifest.json`.
- Links and autonomy: all links are relative and stay inside the skill directory; each skill passes link checks when copied alone without the repository root or sibling skills; no orphaned references.
- Licensing and provenance: per-skill LICENSE/NOTICE present; only relevant mixed-license files and Apache NOTICE are present; canonical upstream URLs and non-clean-room statements are present; package notices and provenance anchors are present; upstream license files match their archive copies.
- Private material scan: no internal project names, host-specific tool names, personal paths, session logs, private schemas or private source text in skills, docs or public tree files.
- Duplication: no duplicate long lines or identical descriptions; maximum 8-word shingle Jaccard remains below the configured threshold.
- Activation: 39/39 static scenarios (16 positive, 8 out-of-domain negative, 15 routing/disambiguation). Scoring is deterministic keyword overlap against descriptions only; it is not a model run and does not prove runtime activation.
- Manifest consistency: 16 skills and every public package file match `manifest.json` (file list, sizes, hashes; per-skill description, line and byte counts, references, license files, upstream license lists, mixed flags).
- Validator result: **0 errors, 0 warnings**.
- Offline regression tests: **28/28 pass** — baseline validates and each injected manifest/file mismatch is rejected, including description, sizes, lines, references, license_files, upstream_licenses, mixed, set, SKILL hash, package file hash/bytes/list, extra skill/license file, missing reference, wrong NOTICE source, non-canonical URL, private term, escaping link and overlong description. Git regressions cover absent/invalid `.gitattributes`, `.git` metadata ignored by the manifest builder and validator, non-Git extra files still rejected alongside `.git`, and clean clones with `core.autocrlf=false` and `core.autocrlf=true` preserving every byte.
- Git integration: in a separate temporary local repository, the initial commit, clean clone with `core.autocrlf=false`, clean clone with `core.autocrlf=true`, manifest and file hashes, both standard Python scripts, and Git tree versus release ZIP were verified. All 16 `SKILL.md` and four `references/*.md` SHA256 values are unchanged from rc.3. No remote repository, push or publication was created.
- Release archive: built outside the public tree and verified against the manifest file list, sizes and hashes.

## Limits

- No model benchmark, live Studio session, in-game run, GUI or plugin test was used. Static checks and static activation scenarios are the only validation claimed for this package; private experiments elsewhere are not evidence for it.
- Static keyword-overlap activation is approximate; semantic activation quality needs human or model review later.
- Similarity/duplication checks are heuristic and do not prove absence of semantic overlap.
- Roblox API behavior must be rechecked against current documentation after engine changes.
- Publication to a remote repository is a separate owner decision; this candidate performs no push or publication.

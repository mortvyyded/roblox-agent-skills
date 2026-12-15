# Changelog

## 1.0.0-rc.3 — 2026-12-15

Publication-readiness candidate: five targeted corrections (PUB-R01…PUB-R05) and a clean public repository tree. Skills outside the listed corrections were not rewritten.

### Changed

- **DataStore (`roblox-datastore-trust`):** removed the categorical claim that `IncrementAsync` returns only the updated value; Roblox documentation pages conflict on whether `DataStoreKeyInfo` is also returned, so runtime return shape must be verified. Clarified metadata/UserIds preservation when key info is absent, including first key creation, while keeping fencing, ownership/lease checks and receipt durability.
- **Audio (`roblox-audio`):** `SoundService.DefaultListenerLocation` values are `Default`, `None`, `Character` and `Camera` (not `World`); the perceptual volume curve is an optional design choice in both the main text and checklist.
- **Animation (`roblox-animation`):** the `Animator` must be in `Workspace` before `LoadAnimation` is called.
- **Public repository tree:** README rewritten without local-staging wording and with explicit runtime-compatibility limits; added `.gitignore`, `CONTRIBUTING.md`, `RELEASE_NOTES.md`, `docs/publication.md`, `docs/verification-report.md` and `.github/workflows/validate.yml`; removed the superseded review report and moved release archives out of the public tree.
- **Manifest and validator:** advanced to `1.0.0-rc.3` with publication-candidate status; validator requires the public files, checks the CI workflow and README wording, rejects release archives in the public tree and scans documentation for internal-project wording. Offline regression suite remains 23 cases.
- **Docs:** updated provenance, third-party notices, compatibility, license gate, README and this changelog for rc.3. Upstream license texts and attribution are unchanged.

### Verification

- Static validator: 16 skills, 39/39 activation scenarios, 0 errors.
- Offline validator regression tests: 23/23 pass.
- Manifest matches the actual public tree and the release archive.
- No remote repository, push, publication, model benchmark, Studio, GUI, plugin or private project file action was performed.

## 1.0.0-rc.2 — 2026-12-15

Point fixes from the independent rc.1 review; skills outside the listed items were left unchanged.

### Changed

- **DataStore (`roblox-datastore-trust`):** clarified single-key atomicity versus recoverable cross-key transactions, durable grant + receipt ID, retry and unknown-outcome handling with idempotent operation ID, concurrent `ProcessReceipt`, ownership/lease checks on every write, stale-writer protection, and `DataStoreKeyInfo` / `UpdateAsync` semantics.
- **Verification (`roblox-verification`):** restored universal Luau-error evidence requirements in the existing `references/evidence-and-reporting.md` (server/Client scope, boot errors, time window, counts, history eviction, handler-call caveat) without expanding the main `SKILL.md`.
- **Audio (`roblox-audio`):** corrected `SoundService.ListenerLocation` to `SoundService.DefaultListenerLocation`, separated modern audio objects from the legacy listener path, set `Sound.Volume` range to 0–10, removed automatic limiting above 1, and clarified resulting-mix clipping and design-chosen volume curves.
- **Animation (`roblox-animation`):** recommended `Animator:LoadAnimation`, marked `Humanoid:LoadAnimation` deprecated, and documented replication and server authority for gameplay outcomes.
- **UI (`roblox-ui-input`):** described `PreferredInput` as a device/recent-interaction dependent preferred primary input, and rechecked accessibility hints against official docs.
- **Provenance:** canonical upstream URLs (`sebattfg/ZeroScript-Free`, `gamedev-skills/awesome-gamedev-agent-skills`), actual versions, commits and source paths; per-skill NOTICE lists only that skill's sources; removed the contradictory clean-room/synthesis claim; upstream LICENSE/NOTICE texts unchanged.
- **Manifest builder:** `build_manifest.py` derives actual license files per skill; `roblox-verification` and `roblox-studio-workflow` no longer declare an absent MIT file.
- **Validator:** checks every per-skill manifest field (`path`, `set`, `license`, `upstream_licenses`, `mixed`, `description`, description length, lines, bytes, SKILL hash, `references`, `license_files`) and the file table. Added `tools/test_validator.py` with 23 offline regression tests.
- **README:** added a plain-language note that GPL-3.0-only Skills may be used while developing a closed-source Roblox project, without automatically making game code a GPL derivative; redistribution of modified copies/derivatives carries GPL obligations; not legal advice or an absolute guarantee.
- **Docs:** updated compatibility, license gate, provenance, third-party notices, review report and manifest for rc.2.

### Verification

- Static validator: 16 skills, 39/39 activation scenarios, 0 errors, 0 warnings.
- Offline validator regression tests: 23/23 pass.
- Manifest: 16 skills, 85 package files, all hashes/sizes/fields consistent.
- No private working-project skills or repository files changed; no model benchmarks, Studio/GUI actions, plugin installs, public repository, push or publication.

## 1.0.0-rc.1 — 2026-12-15

First release candidate of the standalone Roblox Agent Skills package.

### Added

- 16 self-contained Skills (8 core, 8 extensions): `roblox-verification`, `roblox-studio-workflow`, `roblox-luau-architecture`, `roblox-datastore-trust`, `roblox-ui-input`, `roblox-performance`, `roblox-game-feel`, `roblox-world-design`, `roblox-vfx`, `roblox-audio`, `roblox-animation`, `roblox-cutscenes`, `roblox-npc-ai`, `roblox-movement`, `roblox-economy`, `roblox-reference-analysis`.
- English `SKILL.md` files with descriptions under 500 characters, each under 200 lines and 8 KB; references only where they add operational detail.
- Per-skill license gate, `LICENSE` and `NOTICE.md`; mixed-license skills include the preserved MIT and Apache-2.0 texts in their own `LICENSES/` directory.
- Package `README.md`, `THIRD_PARTY_NOTICES.md`, `PROVENANCE.md`, `LICENSES/`, activation map, compatibility notes, license gate, static validator and activation scenarios.
- `manifest.json` with file hashes and skill metadata.

### Provenance decisions

- Audio and game-feel provenance restored from documented upstream sources (ZeroScript-Free GPL-3.0, roblox-brain MIT, awesome-gamedev-agent-skills Apache-2.0). No unverified or private internal-project audio/game-feel text is included.
- Verification is explicitly marked as a mixed work (Apache-derived ladder plus GPL-3.0-only evidence and reporting additions) and is not claimed to be clean-room.
- Roblox API and technical claims checked against official Creator Documentation on 2026-12-15.

### Known limits

- No publication, push, repository creation, plugin installation or model benchmark was performed for this candidate.
- Static validation and static activation scenarios only; no live Roblox Studio run or model activation test is included in this candidate.
- Audio measurement guidance depends on the host environment's ability to capture or probe output.

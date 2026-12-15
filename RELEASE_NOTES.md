# Release notes — v1.0.0-rc.3

**Release type:** Pre-release (release candidate). **Date:** 2026-12-15.

Roblox Agent Skills is a portable set of 16 Agent Skills (8 core, 8 extensions) for building, reviewing and verifying Roblox experiences. Each skill is an independent directory with an English `SKILL.md`, optional references and its own license files.

## Highlights

- Self-contained skills installable individually, as the core set or as the full set.
- Engineering guidance for verification, Studio workflow, Luau architecture, DataStore trust, UI/input, performance, game feel, world design, VFX, audio, animation, cutscenes, NPC AI, movement, economy and reference analysis.
- Per-skill license gate with preserved upstream MIT and Apache-2.0 attribution; combined work is GPL-3.0-only.
- Static validator, offline regression tests and static activation scenarios; CI runs the same checks without models or network calls.

## Changes since 1.0.0-rc.2

- DataStore: documented the conflicting Roblox documentation on `IncrementAsync` key-info return shape instead of asserting one runtime behavior; clarified metadata/UserIds preservation when key info is absent, including new keys; kept fencing and receipt-durability requirements.
- Audio: `SoundService.DefaultListenerLocation` accepts `Default`, `None`, `Character` or `Camera`; the perceptual volume curve is an optional design choice in the main text and checklist.
- Animation: the `Animator` must be in `Workspace` before `LoadAnimation`.
- Public repository readiness: clean README without local-staging wording, contributor guide, release notes, GitHub Actions validation, `.gitignore`, publication metadata and a public verification report.
- Manifest, validator and docs advanced to `1.0.0-rc.3`. Upstream license texts and attribution are unchanged.

## Validation

- Static validator: 16 skills, 39/39 static activation scenarios, 0 errors.
- Offline regression tests: 23/23 pass.
- Manifest and release archive checked for file-list, size and SHA-256 consistency.

Validation is static only. The package has not been run in a live Roblox experience or benchmarked across agent models or runtimes.

## Compatibility and limits

- Agent Skills format with `SKILL.md` frontmatter; descriptions under 500 characters; `SKILL.md` target at most 200 lines and 8 KB.
- No runtime adapter, installer or plugin is bundled. Rojo is optional.
- Verification and audio measurement guidance depends on the host's ability to observe Studio output or capture audio; otherwise the correct result is `Blocked` or `Not tested`.
- Technical claims were checked against official Roblox Creator Documentation on 2026-12-15. Re-verify volatile APIs and limits before relying on them.

## Licensing

Combined package and each skill directory: GPL-3.0-only, with preserved MIT and Apache-2.0 components and upstream notices. Using the instructions while developing a closed-source Roblox project does not by itself make the project's game code a GPL derivative; redistributing modified skills or derivative works carries GPL obligations. This is a plain-language note, not legal advice. See `LICENSE`, `THIRD_PARTY_NOTICES.md`, `PROVENANCE.md` and `docs/license-gate.md`.

The release archive checksum is provided as a `.sha256` release asset.

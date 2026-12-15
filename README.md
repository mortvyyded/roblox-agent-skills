# Roblox Agent Skills

A portable, agent-agnostic skill set for building, reviewing and verifying Roblox experiences. Each skill is a self-contained directory following the Agent Skills layout (`SKILL.md` plus optional `references/`).

**Version:** 1.0.0-rc.3 (2026-12-15). Release status: **Pre-release**. Repository: `mortvyyded/roblox-agent-skills`.

## Purpose

Roblox work fails in predictable ways: unverified claims, client-trusted outcomes, DataStore overwrites, UI that ignores mobile and gamepad, effects that hurt frame rate, animation and camera systems with no cleanup. These skills give an agent concise, practical workflows and checklists for those areas without depending on any particular game, codebase, operating system or agent runtime.

## Composition

16 skills: 8 core and 8 extensions. A skill is installed as its own directory; no skill requires another skill directory to be present.

### Core (8)

| Skill | Use for |
|---|---|
| `roblox-verification` | Test modes, evidence, outcome labels, verification reports |
| `roblox-studio-workflow` | Source of truth, Studio vs files, safe editing and test places |
| `roblox-luau-architecture` | Module boundaries, server authority, remote contracts, boot order |
| `roblox-datastore-trust` | Saves, session locks, migrations, receipts, trades |
| `roblox-ui-input` | Responsive UI, touch/gamepad/mouse/keyboard, accessibility |
| `roblox-performance` | Budgets, profiling, bottlenecks, before/after measurement |
| `roblox-game-feel` | Responsiveness, buffering, hitstop, shake, comfort |
| `roblox-world-design` | Layout, landmarks, routes, cover, sightlines, greyboxing |

### Extensions (8)

| Skill | Use for |
|---|---|
| `roblox-vfx` | Particle/beam/trail effects, telegraphs, cleanup, visual budget |
| `roblox-audio` | Playback models, spatial sound, buses, ducking, loudness measurement |
| `roblox-animation` | AnimationTrack, Animator state, blending, markers, IK, teardown |
| `roblox-cutscenes` | Declarative camera timelines, input/HUD lock, skip and cleanup |
| `roblox-npc-ai` | State machines, pathfinding, perception, telegraphs, spawning |
| `roblox-movement` | Jump, dash, coyote time, buffering, camera-relative control |
| `roblox-economy` | Sources, sinks, prices, pacing, rewards, telemetry |
| `roblox-reference-analysis` | Observation vs inference, original design options |

See [docs/activation-map.md](docs/activation-map.md) for triggers, non-goals and routing.

## Installation

Skills are plain directories. Install what you need into the skills directory your agent runtime reads. The package does not assume a specific runtime or installer.

### Individual skill

Copy one directory from `skills/` (including its `LICENSE`, `NOTICE.md`, and `LICENSES/` if present):

```text
<your-skills-dir>/roblox-audio/
  SKILL.md
  LICENSE
  NOTICE.md
  LICENSES/...
```

Installing one skill this way must not require the package root or any other skill. Relative links in `SKILL.md` point only inside the same directory. The root `LICENSE` and `LICENSES/` in this repository are the canonical archive copies of upstream texts.

### Core set

Copy all eight core directories listed above into your skills directory. Recommended baseline for any Roblox project: `roblox-verification`, `roblox-studio-workflow`, `roblox-luau-architecture`.

### Full set

Copy all 16 directories from `skills/` into your skills directory. You may also keep the repository root for `README.md`, `THIRD_PARTY_NOTICES.md` and `PROVENANCE.md`, but individual skills do not depend on those root documents to function.

## Requirements and compatibility limits

- The Agent Skills format: `SKILL.md` with YAML frontmatter (`name`, `description`, `license`) and a Markdown body. Descriptions are under 500 characters for DSH compatibility.
- `SKILL.md` files are written in English, target at most 200 lines and 8 KB each (actual values are in the manifest).
- A runtime adapter is optional; none is bundled. Skills are instructions for an agent, not executable plugins.
- Roblox-specific guidance implies access to Roblox Studio or a Roblox place workflow and, for verification, the ability to observe Play/Server/Client output, console logs, values or a readable frame. Exact tool names and permissions depend on the host environment.
- Rojo is mentioned only as one possible source-of-truth setup (see `roblox-studio-workflow`); it is not required.
- No skill depends on a particular game codebase, agent runtime, operating system or internal tool name.
- **Validation scope is static only.** Frontmatter, links, license gate, manifest and deterministic activation scenarios are checked. The package has not been exercised in a live Roblox experience or benchmarked across models and agent runtimes; real activation, tool access and runtime behavior may differ by host.
- Roblox APIs change. Facts were checked against official Creator Documentation on 2026-12-15; verify current behavior before relying on a specific property or limit.

See [docs/compatibility.md](docs/compatibility.md) for documented compatibility limits.

## Licensing

- Combined package and each skill directory: **GPL-3.0-only** (`LICENSE`).
- Preserved upstream components: MIT (`roblox-brain`, Copyright 2026 TabooHarmony and contributors) and Apache-2.0 (`awesome-gamedev-agent-skills`, Copyright 2026 Abhishek Barali and contributors), with attribution and NOTICE preserved; ZeroScript-Free is GPL-3.0.
- Every skill passed an individual license gate recorded in [docs/license-gate.md](docs/license-gate.md). Mixed skills carry only the relevant upstream license texts in their own `LICENSES/` directory and state that they are not clean-room.
- GPL-3.0-only skills can be used while developing a closed-source Roblox project: using the instructions in an agent session does not by itself make the project's game code a GPL derivative. Conversely, redistributing a modified copy of these skills or a derivative work based on them carries GPL obligations. This is a plain-language note, not legal advice or an absolute guarantee; consult the license text and qualified counsel for your distribution model.
- See [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md), [PROVENANCE.md](PROVENANCE.md) and [LICENSES/](LICENSES/).

## Repository contents

- `skills/` — 16 self-contained skill directories
- `README.md`, `CHANGELOG.md`, `RELEASE_NOTES.md`, `CONTRIBUTING.md`, `LICENSE`, `manifest.json`
- `THIRD_PARTY_NOTICES.md`, `PROVENANCE.md`, `LICENSES/`
- `docs/activation-map.md`, `docs/compatibility.md`, `docs/license-gate.md`, `docs/verification-report.md`, `docs/publication.md`
- `.github/workflows/validate.yml` — CI running the static validator and offline regression tests
- `.gitignore` — local caches and release archives are not committed
- `tools/validate_rc.py`, `tools/build_manifest.py`, `tools/test_validator.py`, `tools/activation-scenarios.json` — static validator, manifest builder, offline regression tests and activation scenarios (no model calls). `manifest.json` records per-skill metadata, license files, references, byte sizes, physical line counts (`splitlines()`), hashes and the repository file table.

## Static checks

From the repository root:

```text
python tools/validate_rc.py
python tools/test_validator.py
```

The validator checks frontmatter, names, description length, file size/line targets, relative links and skill autonomy, license-gate evidence, provenance/notices, duplicate content, absence of private materials, static activation scenarios and every manifest field including `license_files`, `references`, sizes, `description`, `upstream_licenses` and `mixed`. The regression tests prove that manifest/file mismatches are rejected offline. No command makes network calls or runs models. GitHub Actions runs both commands on pushes and pull requests.

To regenerate `manifest.json` after an intentional file change, run `python tools/build_manifest.py` and then rerun both checks.

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md). Keep skills self-contained, preserve licenses and attribution, and run the validator plus regression tests before opening a pull request.

## What is deliberately excluded

- Private internal project skills and text, including unverified audio and game-feel material.
- Internal source code, data schemas, private documentation, personal paths, session logs and experimental patches.
- Model benchmark results or live Roblox runtime results; static activation scenarios are not a model run.

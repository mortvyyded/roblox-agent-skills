# Provenance

Release candidate 1.0.0-rc.3. This document records where the content came from, how it was transformed, what was excluded and the license-gate decisions.

## Source pool

| Source | Identifier | License (SPDX) | Role |
|---|---|---|---|
| ZeroScript-Free | v1.9.2, commit `32dd8463580ac49fba5434bcc6fb2207aa14a45c`, release asset `ZeroScript-Free-v1.9.2.zip` (sha256 `c8a3da7bdb2123626d4ce7c018a750c234b058263a47dbf4ff5dfd7ed129208a`), https://github.com/sebattfg/ZeroScript-Free | `GPL-3.0-only` | Primary technical skill pool for architecture, security, UI craft, performance, VFX/feel, building, lighting, animation, cutscenes, NPC AI, movement, economy, reference analysis |
| roblox-brain | commit `ceee4aaa5004502e2a51d78b3c33bba44d84742b`, https://github.com/TabooHarmony/roblox-brain | `MIT` | Roblox-specific GUI/input, performance and audio material; animation/camera context |
| awesome-gamedev-agent-skills | commit `93d39af1870675611f2542b4aa417cd42b2314a0`, https://github.com/gamedev-skills/awesome-gamedev-agent-skills | `Apache-2.0` | Verification ladder and studio workflow; game UI/UX, input, performance, audio design, game feel |
| Roblox Creator Documentation | https://create.roblox.com/docs, checked 2026-12-15 | Documentation (facts only) | Verification and correction of API names, limits and behavior |
| Package-authored additions | This package's own structure, wording, checklists, reporting templates, activation map, compatibility notes and validator, contributed as part of the combined work | `GPL-3.0-only` | Not an independent clean-room source where upstream material is present |

The upstream projects are independent; no endorsement is implied. Full license texts and the Apache NOTICE are in root `LICENSES/` and in each mixed skill's `LICENSES/`; exact upstream source paths and attribution are in `THIRD_PARTY_NOTICES.md` and each skill's `NOTICE.md`.

## Transformation record

Every target skill adapts upstream material; no target skill is presented as a clean-room rewrite. Upstream material was read, condensed and rewritten in English around an operational workflow: when to use, method, traps checklist and (where useful) references. No upstream repository was copied wholesale. No upstream build system, plugin code, validator or CI configuration is included. Package-authored additions are licensed GPL-3.0-only as part of the combined derivative work.

| Target skill | Upstream basis | License status |
|---|---|---|
| `roblox-verification` | awesome-gamedev `skills/other-engines/roblox-studio-workflow/SKILL.md` and `references/studio-verification.md` (verification ladder); package GPL-3.0-only evidence classification and report method | Mixed: Apache-2.0 + GPL-3.0-only additions; not clean-room |
| `roblox-studio-workflow` | awesome-gamedev `skills/other-engines/roblox-studio-workflow/SKILL.md` and `references/studio-verification.md`; package GPL-3.0-only safety workflow | Mixed: Apache-2.0 + GPL-3.0-only additions; not clean-room |
| `roblox-luau-architecture` | ZeroScript-Free `skills/luau-architecture-networking.md` | GPL-3.0-only derivative |
| `roblox-datastore-trust` | ZeroScript-Free `skills/security-datastore-trading.md`; official DataStore/ProcessReceipt docs | GPL-3.0-only derivative |
| `roblox-ui-input` | ZeroScript-Free `skills/ui-craftsmanship.md`, `skills/ui-reference-accessibility.md`; roblox-brain GUI/input skills; awesome-gamedev game-ui-ux and input-systems; official input/accessibility docs | Mixed: GPL-3.0-only + MIT + Apache-2.0 |
| `roblox-performance` | ZeroScript-Free `skills/performance-optimization.md`; roblox-brain performance; awesome-gamedev performance-optimization | Mixed: GPL-3.0-only + MIT + Apache-2.0 |
| `roblox-game-feel` | ZeroScript-Free `skills/combat-vfx-gamefeel.md`; awesome-gamedev game-feel; roblox-brain animation/camera context | Mixed: GPL-3.0-only + MIT + Apache-2.0 |
| `roblox-world-design` | ZeroScript-Free `skills/building-architecture.md`, `skills/maps-biomes-atmosphere.md` | GPL-3.0-only derivative |
| `roblox-vfx` | ZeroScript-Free `skills/combat-vfx-gamefeel.md`, `skills/lighting-atmosphere-audio.md`; official ParticleEmitter docs | GPL-3.0-only derivative |
| `roblox-audio` | ZeroScript-Free `skills/lighting-atmosphere-audio.md`; roblox-brain audio; awesome-gamedev audio-design; official audio docs | Mixed: GPL-3.0-only + MIT + Apache-2.0 |
| `roblox-animation` | ZeroScript-Free `skills/animations-rigging-procedural.md`, `skills/creatures-facial-state-machines.md`; official Animator/AnimationTrack/IKControl docs | GPL-3.0-only derivative |
| `roblox-cutscenes` | ZeroScript-Free `skills/cutscenes-cinematics.md` | GPL-3.0-only derivative |
| `roblox-npc-ai` | ZeroScript-Free `skills/npc-ai-pathfinding.md` | GPL-3.0-only derivative |
| `roblox-movement` | ZeroScript-Free `skills/camera-movement-physics.md` | GPL-3.0-only derivative |
| `roblox-economy` | ZeroScript-Free `skills/economy-progression-loops.md` | GPL-3.0-only derivative |
| `roblox-reference-analysis` | ZeroScript-Free `skills/game-recreation-1to1.md`, reframed toward observation versus inference and original design options | GPL-3.0-only derivative |

## Audio and game-feel provenance (restored)

Audio and game-feel had questionable provenance in earlier work. For this package they were rebuilt only from confirmed licensed sources:

- `roblox-audio`: ZeroScript-Free `skills/lighting-atmosphere-audio.md` (GPL-3.0) + roblox-brain `roblox-audio` (MIT) + awesome-gamedev `audio-design` (Apache-2.0) + official Roblox audio/API docs. Roblox playback models and API names were checked against documentation, including `SoundService.DefaultListenerLocation`, `Sound.Volume` and mix clipping.
- `roblox-game-feel`: ZeroScript-Free `skills/combat-vfx-gamefeel.md` (GPL-3.0) + awesome-gamedev `game-feel` (Apache-2.0) + roblox-brain `roblox-animation-vfx` and `roblox-camera` (MIT) + package GPL-3.0-only synthesis.

Private internal-project audio and game-feel texts were **not** used, paraphrased or consulted as source content for this package. Their mere existence as working skills is not a source. Any future reuse would require an explicit license decision, not a rephrase.

## Excluded or not carried over

- No private internal-project scripts, schemas, config, private docs, personal paths, session logs or experimental patches.
- No unverified borrowings; candidates without a confirmed source were not included.
- No model benchmarks, live installation or Studio experiment results are claimed as validation of this public package. Experiments on private/internal codebases, if any exist elsewhere, are not evidence about this public skill set.
- No upstream plugin code, installer or Git history is bundled.

## License gate decisions

- Combined work and each skill directory are licensed `GPL-3.0-only`, compatible with including GPL-3.0, MIT and Apache-2.0 components.
- MIT and Apache-2.0 copyright, license text and NOTICE are preserved at package and per-skill level for exactly the skills that use those sources.
- Every skill states it is a derivative/combined work where upstream material is present; none claims clean-room status. `roblox-verification` is mixed because its verification ladder adapts Apache-2.0 material, not because it copies text from another target skill, and is not marked CLEAN.
- All 16 target skills passed the gate. No accepted candidate was dropped for licensing; no unlicensed candidate was added.

## Verification date

API and technical checks: 2026-12-15, against official Roblox Creator Documentation (DataStore limits and best practices, ProcessReceipt and session locking, Audio objects, Input/Action System and PreferredInput, GuiService accessibility properties, AnimationTrack/Animator/IKControl, ParticleEmitter). Re-verify before relying on exact limits or property behavior.

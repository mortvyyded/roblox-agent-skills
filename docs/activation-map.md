# Activation map

How to route a Roblox task to one skill (or a small ordered set). Every skill is independent; routing is a reading recommendation, not a runtime dependency.

## Quick routing

| Task signal | Primary skill | Additional skills only if needed |
|---|---|---|
| "Does this change actually work?", test evidence, pass/fail/blocked report | `roblox-verification` | Domain skill being tested |
| Edit path, source of truth, Studio vs files, test place, publish guard | `roblox-studio-workflow` | `roblox-verification` |
| Server authority, remotes, module boundaries, boot order, replication | `roblox-luau-architecture` | `roblox-datastore-trust`, `roblox-verification` |
| Player data, lost saves, duplicates, receipts, session locks, trades | `roblox-datastore-trust` | `roblox-luau-architecture`, `roblox-verification` |
| HUD, menu, layout, touch/gamepad/desktop focus, accessibility | `roblox-ui-input` | `roblox-game-feel` |
| Frame time, stutter, memory, load time, profiling, budgets | `roblox-performance` | `roblox-vfx` for effect cost |
| Responsiveness, buffering, hitstop, camera shake, comfort | `roblox-game-feel` | `roblox-animation`, `roblox-audio`, `roblox-vfx` |
| Zone/level layout, greybox, landmarks, cover, sightlines, fog readability | `roblox-world-design` | `roblox-vfx`, `roblox-performance` |
| Particle effects, beams, trails, telegraphs, effect cleanup | `roblox-vfx` | `roblox-performance`, `roblox-game-feel` |
| Sound playback, spatial audio, music, buses, ducking, loudness | `roblox-audio` | `roblox-game-feel` |
| AnimationTrack, Animator blending, markers, IK, stuck poses | `roblox-animation` | `roblox-game-feel`, `roblox-movement` |
| Intro/reveal/boss camera sequence, skip, input/HUD restore | `roblox-cutscenes` | `roblox-animation`, `roblox-ui-input` |
| Enemy/NPC state machine, pathfinding, perception, telegraphs | `roblox-npc-ai` | `roblox-animation`, `roblox-performance` |
| Walk/sprint/jump/dash/parkour, coyote time, input buffer | `roblox-movement` | `roblox-game-feel`, `roblox-luau-architecture` |
| Rewards, prices, sinks, sources, pacing, economy telemetry | `roblox-economy` | `roblox-datastore-trust` |
| Studying another game, observation vs inference, original options | `roblox-reference-analysis` | `roblox-world-design`, `roblox-game-feel` |

## Disambiguation rules

- **UI vs game feel:** layout, focus, touch targets and accessibility go to `roblox-ui-input`; responsiveness, hitstop, shake, easing and comfort of actions go to `roblox-game-feel`. A single task may read both, UI first if the control cannot be reached.
- **Game feel vs audio vs VFX:** game feel owns timing and rules; audio owns sound playback/mix; VFX owns visual effects. Do not use the game-feel skill as a substitute for audio or particle engineering.
- **Sound vs UI:** a sound problem on a button is audio, not UI. A button that cannot be focused is UI, not audio.
- **Animation vs cutscenes:** rig/AnimationTrack/Animator/IK problems are animation; scripted camera ownership, skip paths and restoring input/HUD are cutscenes.
- **Movement vs animation:** gameplay movement semantics (coyote time, jump buffer, dash) are movement; how a pose plays/blends/cleans up is animation.
- **Architecture vs datastore trust:** remote contracts and module boundaries are architecture; persistence, transactions, locks and receipts are datastore trust.
- **Economy vs datastore trust:** prices, sources and sinks are economy; whether a grant is atomic, durable and deduplicated is datastore trust.
- **World design vs VFX:** spatial layout and readability under final lighting/fog are world design; individual particle/beam/telegraph construction is VFX.
- **Verification is cross-cutting.** For any domain change, read the domain skill first, then `roblox-verification` to choose evidence and label the result honestly.
- **Studio workflow is the edit/runtime harness.** Read it when the question is where/how to edit or which environment is authoritative; not for feature-specific design.

## Out of scope

Prompts about other engines or non-Roblox tooling (Unity, Unreal, Blender, Python services, Office documents, general networking, cooking, etc.) should not activate any skill in this package. Prompts about Roblox Studio installation, plugin setup or account/billing issues are not covered; the package offers no installer or plugin.

## Static activation scenarios

`tools/activation-scenarios.json` contains positive, negative, out-of-domain and routing-confusion cases. `tools/validate_rc.py` checks them with a **deterministic keyword-overlap score against each skill's frontmatter description** — no model is invoked. This is a regression guard for description coverage and ambiguity, not evidence of real model routing quality. A pass means the designed keywords separate the cases under that simple rule; it does not replace a later, separately approved model benchmark.

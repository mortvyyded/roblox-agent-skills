# Third-party notices

Roblox Agent Skills release candidate 1.0.0-rc.3 is distributed under GPL-3.0-only (`LICENSE`). It includes adapted material from the upstream projects below. Upstream license texts are preserved unchanged in `LICENSES/` and, per skill, in each skill's `LICENSES/`.

## ZeroScript-Free

- Project: ZeroScript-Free v1.9.2, release asset `ZeroScript-Free-v1.9.2.zip` (sha256 `c8a3da7bdb2123626d4ce7c018a750c234b058263a47dbf4ff5dfd7ed129208a`)
- Canonical repository: https://github.com/sebattfg/ZeroScript-Free (tag `v1.9.2`, commit `32dd8463580ac49fba5434bcc6fb2207aa14a45c`)
- License: GPL-3.0 (SPDX: `GPL-3.0-only`)
- License copy: `LICENSES/GPL-3.0-ZeroScript-Free.txt` (identical to `LICENSE`)
- Upstream source paths (relative to `ZeroScript-Free/` inside the release asset) and target skills:
  - `skills/luau-architecture-networking.md` → `roblox-luau-architecture`
  - `skills/security-datastore-trading.md` → `roblox-datastore-trust`
  - `skills/ui-craftsmanship.md`, `skills/ui-reference-accessibility.md` → `roblox-ui-input`
  - `skills/performance-optimization.md` → `roblox-performance`
  - `skills/combat-vfx-gamefeel.md` → `roblox-game-feel`, `roblox-vfx`
  - `skills/building-architecture.md`, `skills/maps-biomes-atmosphere.md` → `roblox-world-design`
  - `skills/lighting-atmosphere-audio.md` → `roblox-audio`, `roblox-vfx`
  - `skills/animations-rigging-procedural.md`, `skills/creatures-facial-state-machines.md` → `roblox-animation`
  - `skills/cutscenes-cinematics.md` → `roblox-cutscenes`
  - `skills/npc-ai-pathfinding.md` → `roblox-npc-ai`
  - `skills/camera-movement-physics.md` → `roblox-movement`
  - `skills/economy-progression-loops.md` → `roblox-economy`
  - `skills/game-recreation-1to1.md` → `roblox-reference-analysis`
- Changes: condensed, reorganized, rewritten in English and scoped to each target skill.

## roblox-brain

- Project: roblox-brain, commit `ceee4aaa5004502e2a51d78b3c33bba44d84742b`
- Canonical repository: https://github.com/TabooHarmony/roblox-brain
- License: MIT; Copyright (c) 2026 TabooHarmony
- License copy: `LICENSES/MIT-roblox-brain.txt`
- Upstream source paths and target skills:
  - `skills/gameplay/roblox-gui/SKILL.md`, `skills/gameplay/roblox-gui/references/full.md`, `skills/gameplay/roblox-input/SKILL.md`, `skills/gameplay/roblox-input/references/full.md` → `roblox-ui-input`
  - `skills/core/roblox-performance/SKILL.md`, `skills/core/roblox-performance/references/full.md` → `roblox-performance`
  - `skills/gameplay/roblox-audio/SKILL.md`, `skills/gameplay/roblox-audio/references/full.md` → `roblox-audio`
  - `skills/gameplay/roblox-animation-vfx/SKILL.md`, `skills/gameplay/roblox-animation-vfx/references/full.md`, `skills/gameplay/roblox-camera/SKILL.md`, `skills/gameplay/roblox-camera/references/full.md` → `roblox-game-feel`
- Changes: adapted and condensed; no endorsement by the upstream authors is implied.

## awesome-gamedev-agent-skills

- Project: awesome-gamedev-agent-skills, commit `93d39af1870675611f2542b4aa417cd42b2314a0`
- Canonical repository: https://github.com/gamedev-skills/awesome-gamedev-agent-skills
- License: Apache-2.0; Copyright 2026 Abhishek Barali and contributors
- License copy: `LICENSES/Apache-2.0-awesome-gamedev-agent-skills.txt`
- NOTICE copy: `LICENSES/NOTICE-awesome-gamedev-agent-skills.txt` (unmodified)
- Upstream source paths and target skills:
  - `skills/other-engines/roblox-studio-workflow/SKILL.md`, `skills/other-engines/roblox-studio-workflow/references/studio-verification.md` → `roblox-verification`, `roblox-studio-workflow`
  - `skills/disciplines/game-ui-ux/SKILL.md`, `skills/disciplines/game-ui-ux/references/layout-and-flow.md`, `skills/disciplines/input-systems/SKILL.md`, `skills/disciplines/input-systems/references/buffering-and-accessibility.md` → `roblox-ui-input`
  - `skills/disciplines/performance-optimization/SKILL.md`, `skills/disciplines/performance-optimization/references/profiling-and-budgets.md` → `roblox-performance`
  - `skills/disciplines/audio-design/SKILL.md`, `skills/disciplines/audio-design/references/adaptive-music.md` → `roblox-audio`
  - `skills/disciplines/game-feel/SKILL.md`, `skills/disciplines/game-feel/references/feedback-recipes.md` → `roblox-game-feel`
- Changes: adapted, condensed and reorganized for Roblox Agent Skills. Modified files are the corresponding `SKILL.md` files in this package.

Each target skill has its own `NOTICE.md` listing exactly the upstream sources used by that skill. `roblox-verification` and `roblox-studio-workflow` use only the Apache-2.0 source above; `roblox-luau-architecture`, `roblox-datastore-trust`, `roblox-world-design`, `roblox-vfx`, `roblox-animation`, `roblox-cutscenes`, `roblox-npc-ai`, `roblox-movement`, `roblox-economy` and `roblox-reference-analysis` use only ZeroScript-Free; `roblox-ui-input`, `roblox-performance`, `roblox-audio` and `roblox-game-feel` combine all three upstream projects.

## Roblox Creator Documentation

- Source: https://create.roblox.com/docs
- Used to verify API names, documented limits and behavior for DataStore, ProcessReceipt, Audio, Input, Animation, ParticleEmitter, GuiService and accessibility claims (checked 2026-12-15).
- Documentation text is not redistributed; only factual API names, constraints and behavior summaries appear in the skills. Roblox is a trademark of Roblox Corporation; this package is not affiliated with or endorsed by Roblox Corporation.

## Excluded sources

Private internal-project skills and material are not third-party sources of this package and are not included. See `PROVENANCE.md` for the provenance decision on audio and game-feel.

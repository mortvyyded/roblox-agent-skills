# Per-skill license gate

Gate criteria for release candidate 1.0.0-rc.3:

1. Every substantive source is identified with project, version/commit and license text.
2. No unverified or private internal-project text is used, paraphrased or treated as clean-room because it was reworded.
3. Combined work and every skill directory can be distributed under `GPL-3.0-only` with preserved MIT and Apache-2.0 rights.
4. Attribution, copyright, license texts and NOTICE for mixed components ship with the package and inside each mixed skill directory.
5. Excluded material (private sources, logs, personal paths, internal schemas) is absent.

| Skill | Set | Source pool | SPDX of skill | Gate |
|---|---|---|---|---|
| `roblox-verification` | core | Apache-2.0 awesome-gamedev workflow + GPL-3.0-only additions | `GPL-3.0-only` (contains Apache-2.0 material) | PASS — mixed, not clean-room |
| `roblox-studio-workflow` | core | Apache-2.0 awesome-gamedev workflow + GPL-3.0-only additions | `GPL-3.0-only` (contains Apache-2.0 material) | PASS — mixed, not clean-room |
| `roblox-luau-architecture` | core | ZeroScript-Free GPL-3.0 + GPL-3.0-only additions | `GPL-3.0-only` | PASS — derivative, not clean-room |
| `roblox-datastore-trust` | core | ZeroScript-Free GPL-3.0 + GPL-3.0-only additions + official docs (facts) | `GPL-3.0-only` | PASS — derivative, not clean-room |
| `roblox-ui-input` | core | ZeroScript GPL-3.0 + roblox-brain MIT + awesome-gamedev Apache-2.0 + GPL-3.0-only additions + official docs (facts) | `GPL-3.0-only` (contains MIT, Apache-2.0) | PASS — mixed, not clean-room |
| `roblox-performance` | core | ZeroScript GPL-3.0 + roblox-brain MIT + awesome-gamedev Apache-2.0 + GPL-3.0-only additions | `GPL-3.0-only` (contains MIT, Apache-2.0) | PASS — mixed, not clean-room |
| `roblox-game-feel` | core | ZeroScript GPL-3.0 + roblox-brain MIT + awesome-gamedev Apache-2.0 + GPL-3.0-only additions | `GPL-3.0-only` (contains MIT, Apache-2.0) | PASS — mixed, not clean-room |
| `roblox-world-design` | core | ZeroScript-Free GPL-3.0 + GPL-3.0-only additions | `GPL-3.0-only` | PASS — derivative, not clean-room |
| `roblox-vfx` | extension | ZeroScript GPL-3.0 + GPL-3.0-only additions + official docs (facts) | `GPL-3.0-only` | PASS — derivative, not clean-room |
| `roblox-audio` | extension | ZeroScript GPL-3.0 + roblox-brain MIT + awesome-gamedev Apache-2.0 + GPL-3.0-only additions + official docs | `GPL-3.0-only` (contains MIT, Apache-2.0) | PASS — provenance restored; mixed, not clean-room |
| `roblox-animation` | extension | ZeroScript GPL-3.0 + GPL-3.0-only additions + official docs (facts) | `GPL-3.0-only` | PASS — derivative, not clean-room |
| `roblox-cutscenes` | extension | ZeroScript GPL-3.0 + GPL-3.0-only additions | `GPL-3.0-only` | PASS — derivative, not clean-room |
| `roblox-npc-ai` | extension | ZeroScript GPL-3.0 + GPL-3.0-only additions | `GPL-3.0-only` | PASS — derivative, not clean-room |
| `roblox-movement` | extension | ZeroScript GPL-3.0 + GPL-3.0-only additions | `GPL-3.0-only` | PASS — derivative, not clean-room |
| `roblox-economy` | extension | ZeroScript GPL-3.0 + GPL-3.0-only additions | `GPL-3.0-only` | PASS — derivative, not clean-room |
| `roblox-reference-analysis` | extension | ZeroScript GPL-3.0 + GPL-3.0-only additions | `GPL-3.0-only` | PASS — derivative, not clean-room |

## Results

- 16 of 16 target skills pass.
- 0 excluded for license failure; 0 added from unverified sources.
- Mixed skills carry the relevant upstream license texts next to their `SKILL.md`, alongside `LICENSE` (GPL-3.0) and `NOTICE.md`. `roblox-verification` and `roblox-studio-workflow` carry Apache-2.0 + NOTICE; `roblox-ui-input`, `roblox-performance`, `roblox-audio` and `roblox-game-feel` carry MIT + Apache-2.0 + NOTICE.
- GPL-only skills carry `LICENSE` and `NOTICE.md`; upstream full texts are also archived in the package root `LICENSES/`.

## Notes on PC-R01

`roblox-verification` is **not** labelled CLEAN: its verification-ladder structure is adapted from Apache-2.0 material. It carries the Apache license and attribution. The word "clean-room" appears only to deny that status, not to assert it.

## Use note

GPL-3.0-only Skills can be used while developing a closed-source Roblox project; using the instructions does not by itself make the project's game code a GPL derivative. Redistributing modified copies or derivative works of the Skills does carry GPL obligations. This is a plain-language note, not legal advice or an absolute guarantee.

## Open condition

The combined package is licensed GPL-3.0-only. Final distribution and publication remain decisions of the copyright holder.

# Compatibility

## Specification and host format

- Each skill uses the Agent Skills directory layout: `skills/<name>/SKILL.md` with optional `references/` and supporting license files.
- Frontmatter fields per skill: `name`, `description`, `license`. `name` is lowercase kebab-case and equals the directory name.
- `description` is plain text, under 500 characters (DSH-compatible limit), and states both when to use the skill and what it does not cover.
- `SKILL.md` size target: at most 200 lines and 8 KB per file. All 16 skills are within both limits. Line counts are physical lines from Python `str.splitlines()` (LF line endings in this package), recorded in `manifest.json`. Byte sizes are UTF-8 bytes on disk.
- Body language: English. Activation map, compatibility, license gate and provenance are in English for portability; review documentation may be translated externally.

## Runtime assumptions

- A host that discovers skills by reading `SKILL.md` frontmatter and lets an agent load the body on demand. No custom loader, plugin, command-line tool or runtime adapter is required. No adapter is bundled.
- The agent needs a way to read files and to work with a Roblox place: Studio interaction or a Studio bridge/MCP-style interface, or file-based editing plus test execution in Studio. Exact tool names, permissions and UI differ by host; skills describe capabilities, not host-specific tool calls.
- Skills do not assume a particular operating system, shell, editor or model provider.
- Skills do not mention any internal project, asset, data schema or host-specific tool name.

## Roblox environment assumptions

- Targets Roblox experiences built in Studio and Luau, including client/server DataModel separation.
- Rojo is optional. `roblox-studio-workflow` describes both file-synced and direct-Studio projects and tells the agent to discover which applies.
- Verification guidance depends on being able to observe Play/Server/Client output, console logs, live values or a readable frame. Where a host cannot do so, the correct result is `Blocked` or `Not tested`, not a claimed pass.
- Audio measurement guidance depends on the host having an audio capture or probe capability. If not available, the skill requires marking the mix unverified.

## Platform API currency

Roblox APIs and limits change. Technical claims were checked against official Creator Documentation on 2026-12-15. Notable volatile items to re-verify before use:

- DataStore request budgets, per-key throughput, value size and queue limits; ProcessReceipt decision semantics and retry behavior; `DataStoreKeyInfo` and its `GetMetadata` / `GetUserIds` methods. Roblox documentation pages conflict on whether `IncrementAsync` also returns `DataStoreKeyInfo`; do not rely on a runtime return shape without checking it. Metadata and user IDs must be passed explicitly when key info is absent, including on first key creation. Fencing/lease checks on every write and durable receipt IDs remain required.
- Audio object graph API (`AudioPlayer`, `AudioEmitter`, `AudioListener`, `AudioDeviceOutput`, `Wire`). Modern audio uses `SoundService.DefaultListenerLocation` with values `Default`, `None`, `Character` or `Camera` (controlling automatic `AudioListener` placement) and explicit `AudioListener` instances; the legacy listener path uses `SoundService.ListenerType`, `ListenerObject` and `ListenerCFrame`. `SoundService.ListenerLocation` is not a valid property. `Sound.Volume` accepts values from 0 to 10; the perceptual volume curve is an optional design choice, and clipping must be checked on the resulting mix.
- Input Action System API and `UserInputService.PreferredInput` (the device-dependent preferred primary input, shaped by recent interaction, not simply the last input event). Accessibility properties on `GuiService` such as reduced motion and preferred text size are treated as host hints.
- Animation: prefer `Animator:LoadAnimation`; `Humanoid:LoadAnimation` is deprecated. The `Animator` must be in `Workspace` before `LoadAnimation` is called. Replication depends on where the `Animator`/track is created and played, and gameplay outcomes remain server-authoritative rather than trusting local animation completion. ParticleEmitter property semantics also change.

Skills state constraints rather than exhaustive API tables so they age better. When a live environment disagrees with a skill, trust the live documentation and record the discrepancy.

## Exclusions and non-goals

- Not a Roblox Studio installer, plugin, toolchain or CI system.
- Not a monetization, legal or privacy compliance guarantee; economy and purchase skills describe engineering practice, not platform policy advice.
- No live game, codebase or public release was tested against this package. The verification claim for this release candidate is **static validation only** plus documented source/API review. CI runs the same static validator and offline regression tests; it does not run Roblox or an agent model. Do not present static checks or private-codebase experiments as public package validation.
- No model benchmark was run; static activation scenarios only approximate description-based routing.

## Versioning

- Package version: `1.0.0-rc.3` (`manifest.json`, `CHANGELOG.md`).
- Skills are versioned with the package in this release candidate. Per-skill changes should update `CHANGELOG.md` and the manifest hash list.

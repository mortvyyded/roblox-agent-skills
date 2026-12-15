---
name: roblox-cutscenes
description: "Use when building or debugging a Roblox cutscene, reveal or camera sequence: declarative timelines, camera ownership, blending, input and HUD control, skip and interrupt paths, respawn cleanup and restoring player control."
license: GPL-3.0-only
---

# Roblox cutscenes

A cutscene is a temporary transfer of control: camera, input and sometimes character movement move from the player to a script, then return reliably. The hard part is not the camera move; it is making the transfer safe when a player dies, leaves, skips or another system tries to take the camera.

## When to use

- Building an intro, reveal, boss entrance, reward sequence or scripted camera move.
- The camera snaps back, the player stays frozen, or the HUD/input breaks after a sequence.
- A cutscene fights with normal camera control or respawn.

## Design as a timeline

Write the sequence as explicit beats with start times and durations:

```text
[0.0] take camera + lock input
[0.3] camera A → B (ease, 1.2 s)
[1.5] show subject / play animation / spawn effect
[3.0] camera B → C
[4.5] release camera + input, restore HUD
```

- Use a declarative timeline or tween list with a single controller. Do not scatter waits across many scripts.
- Every step needs a skip/fast-forward behavior: skip should jump to the end state, not just stop the camera tween mid-move.
- Give each timeline an owner token (a session id). If a new cutscene or a respawn starts, the old timeline checks the token and exits without touching state.

## Camera ownership

- `Camera.CameraType = Enum.CameraType.Scriptable` while you control it. Save the previous `CameraType`, `CameraSubject`, `CFrame` and `FieldOfView` before taking over.
- Set camera `CFrame` from a consistent basis: `CFrame.lookAt(eye, target, up)` avoids accidental roll. For smooth paths, use a deterministic curve and move the camera once per render step (`RunService.RenderStepped` or `BindToRenderStep`) rather than per physics step.
- If both a camera script and a cutscene write the camera in the same frame, define priority. The cutscene should explicitly disable or yield the normal camera controller while active, then hand back cleanly.
- On finish, restore the saved state (or the current valid subject camera if the character changed) and set `CameraType` back. Never leave `Scriptable` after the sequence.
- On mobile, keep motion smooth and respect reduced-motion settings where possible (for example shorten or cut large camera sweeps).

## Input, character and HUD

- Lock gameplay actions while the sequence runs, but keep the skip control available. Use a context-aware input approach so the skip button does not also trigger an attack.
- Disable or hide HUD elements that compete with the scene; restore their previous visibility, not a hard-coded default.
- If the character is anchored or frozen, store the previous state and restore it. If you teleport the character, ensure it is server-valid or replicated as appropriate, and handle collisions.
- Decide what happens to other players: a cutscene for one player should usually be client-local and must not freeze everyone.

## Failure and cleanup paths

Test these paths for every sequence:

- player skips at each stage;
- player dies during the sequence;
- character respawns (including automatic respawn), or player leaves and rejoins;
- another cutscene or modal starts;
- script error mid-timeline.

Use a `pcall`/cleanup guard or equivalent so that camera, input, HUD, anchoring and connections are released even on failure. Cleanup must be idempotent.

## Checklist

- [ ] Timeline has explicit beats, durations and a skip behavior.
- [ ] Camera state saved and restored; normal camera controller resumes.
- [ ] Input locked for gameplay; skip still works; no input bleed after end.
- [ ] HUD visibility restored to previous state.
- [ ] Character anchor/position state restored.
- [ ] Owner token prevents stale timelines from acting after interruption.
- [ ] Cleanup runs on skip, death, respawn, leave, new sequence and error.
- [ ] Camera motion comfortable and checked on phone aspect.

## Provenance note

Adapted from GPL-3.0 ZeroScript cutscenes/cinematics material. See `LICENSE` and `NOTICE.md`.

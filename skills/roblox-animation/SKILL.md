---
name: roblox-animation
description: "Use when designing or troubleshooting Roblox animation: AnimationTrack playback, Animator state, rig and pose ownership, blending, markers, IK, procedural motion, hit timing, interruption and cleanup. Not for camera cutscenes or character movement code."
license: GPL-3.0-only
---

# Roblox animation

Animation in Roblox is playback plus ownership. Many bugs come from two scripts driving the same rig, from tracks that never stop, or from a gameplay hit that fires on a different frame than the visible swing.

## When to use

- Playing, blending, interrupting or cleaning up character, weapon or prop animations.
- A pose sticks, snaps, blends badly or vanishes after respawn.
- An attack or interaction is visually out of sync with its gameplay effect.
- You need procedural secondary motion, IK or rig setup guidance.

## Playback model

- An `Animator` (inside a `Humanoid`, or used with an `AnimationController` for non-Humanoid rigs) loads and plays `Animation` assets as `AnimationTrack`s. Use `Animator:LoadAnimation`; `Humanoid:LoadAnimation` is deprecated. `Animator` owns playback and replication. `LoadAnimation` returns a new track each call; use `GetTrackByAnimationId` when you need an existing one. The `Animator` must be in `Workspace` before calling `LoadAnimation`.
- Replication: an `Animator` under the player's `Humanoid`/`AnimationController` in the character replicates tracks started on that player's client to the server and other clients. An `Animator` not in a player's character (for example a server-owned NPC or prop rig) must have its animations loaded and played on the server to replicate. The `Animator` itself must originate on the server and replicate to clients; a locally created client `Animator` does not replicate its tracks.
- A track has `Priority` (higher wins over lower when weights conflict), `WeightCurrent`, `WeightTarget`, `Speed` and `TimePosition`. `AdjustSpeed(speed)` changes playback speed (for example 0.5 or 2). Fade with `AdjustWeight` over an explicit time.
- `AnimationTrack.Stopped` fires when playback ends or is stopped; `DidLoop` indicates loop iteration. Use `GetMarkerReachedSignal(name)` for animation events keyed to authored markers instead of guessing with `task.wait`.
- Stop or fade out every track you start on state change, death and respawn. Keep references to tracks and connections so you can disconnect them.
- One owner drives the rig. If two systems play against the same joints, they fight over pose. Layers (for example a base locomotion layer and an additive upper-body action layer) need explicit priority and weight rules.

## Designing action animation

1. **Timeline:** wind-up → active → recovery. Decide which frames correspond to the gameplay start, hit check and end. Put markers in the animation for these events where possible.
2. **Gameplay sync:** trigger the hit from the marker or from a server-authoritative timestamp, not from an arbitrary delay. Latency and playback speed change timing; markers travel with the animation. Animation markers and `Stopped` signals are presentation events: the server must validate the gameplay action, range, cooldown and target state itself rather than trusting a client-played track or marker to authorize damage, rewards or state changes.
3. **Root and rig ownership:** know whether animation moves the root or whether movement code does. Avoid double-applying root motion. Keep hitboxes and collision attached to the intended rig state.
4. **Cancels and interrupts:** define which states can interrupt which, and what happens to the old track (fade time, weight, reset). On interruption, reset any procedural offsets applied on top.
5. **Blending:** use fades for transitions on the same layer; use additive tracks or layered priorities for actions that should leave locomotion intact. Watch for tracks staying at zero weight but still playing.

## Procedural motion and IK

- Procedural offsets (recoil, breathing, aim sway) should be applied and removed by one owner, usually after the base animation. Do not write the same joint from two systems in the same frame.
- Use `IKControl` for feet, hands and look-at targets when the chain is appropriate; set weights and targets smoothly and disable when unused. Verify the rig exposes the required joints/parts.
- For two-bone or chain IK, test extreme poses and transitions; clamping and smoothing avoid pops. IK targets should not teleport when a character respawns or a tool is equipped.
- Procedural animation must be deterministic enough for gameplay timing; avoid letting visual smoothing delay the actual action window.

## Rig and asset hygiene

- Animations are assets with IDs; keep a clear mapping from state/action to asset ID and playback speed. A missing or failed animation load should fail gracefully, not leave the rig in a default pose with no feedback.
- Check rig type compatibility (R6 versus R15 versus custom rigs). The same animation asset may look different or not apply to another rig.
- Preload critical animations to avoid a default-pose flash on first use.
- Remove placeholder or debug poses before shipping.

## Checklist

- [ ] One system owns pose per rig; priority and weight rules are explicit.
- [ ] Hit/action events align with visible frames; markers used where available.
- [ ] Tracks fade/stop on state change, death, respawn and teardown; connections disconnected.
- [ ] Procedural offsets removed when their state ends; no double transform on a joint.
- [ ] IK targets and weights reset; IK disabled when unused.
- [ ] Rig compatibility and fallback checked.
- [ ] No default-pose flash on first use (preload).

## References

- [Animation state and teardown checklist](references/animation-lifecycle.md) — use when debugging stuck poses or blended actions.

## Provenance note

Adapted from GPL-3.0 ZeroScript animation/rigging/procedural and creature/facial state-machine material. Roblox Animator/AnimationTrack/IKControl behavior was checked against Creator Documentation. See `LICENSE` and `NOTICE.md`.

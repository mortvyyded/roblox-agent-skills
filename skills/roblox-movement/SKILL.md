---
name: roblox-movement
description: "Use when changing or verifying Roblox movement: walk, sprint, jump, dash, parkour, camera-relative control, coyote time, input buffering, landing recovery, ground and air transitions, platformer feel and server checks."
license: GPL-3.0-only
---

# Roblox movement

Movement defines how the player relates to the world. Most complaints about movement are about predictability and response: did the character do what I pressed, when I pressed it, and did I understand why not?

## When to use

- Tuning walk, sprint, jump, dash, slide, climb or parkour.
- A jump feels unreliable, a dash goes the wrong way, or input is dropped after landing.
- Client movement feel and server validation disagree.

## Core model

Define movement as states and transitions: grounded, jumping/rising, falling, dashing, sliding, climbing, stunned. For each state: horizontal speed, vertical behavior, control authority, collision rules, cancels and exit conditions.

- **Camera-relative input:** convert move input through the camera's yaw, flatten vertical component, normalize the vector so diagonal speed is not faster. Use the player's current camera basis, not a fixed world axis.
- **Acceleration:** instant velocity changes feel twitchy for walking and unresponsive for some action games. Choose an acceleration/deceleration time deliberately and apply it consistently to ground and air as designed.
- **Jump:** use the Humanoid's jump mechanism where it fits, or a controlled physics/velocity approach. Watch `Humanoid.HipHeight`, `JumpPower`/`JumpHeight`, gravity and `HumanoidStateType` transitions. Do not fight the Humanoid with conflicting vertical forces.
- **Coyote time:** allow a short grace window after walking off a ledge where jump still works (commonly around 0.1 s; tune by feel). It reduces "I pressed jump" frustration without letting players fly.
- **Jump buffering:** remember a jump press shortly before landing and execute on landing; buffer window commonly around 0.1–0.15 s. Respect whether the player is stunned or in a locked state.
- **Landing recovery:** decide how much control returns on landing. Long recovery without buffering feels unresponsive; none makes movement floaty in action contexts.
- **Dash:** direction from current input (or facing when no input), fixed distance/time or speed curve, explicit invulnerability or collision rules, cooldown, and cancellation rules. Visual/audio start feedback should be immediate on the client.
- **Parkour:** wall detection via raycasts/overlap checks from a known body origin, ledge grab rules, climb speed and top transition. Always include a fail-safe so the character cannot stick to geometry, and test corners and thin parts.

## Server authority

Decide early what is client-driven and what the server validates. Roblox characters are simulated on the client; the server sees replication. For movement abilities:

- Validate cooldowns, energy and state changes on the server from replicated state, not from a client-sent position claim.
- Cap speed and dash distance server-side with reasonable tolerance for latency. Avoid teleport corrections that jitter legitimate fast movement.
- For competitive or anti-cheat contexts, use server-side sanity checks and rate limits; do not trust client timestamps or arbitrary destination positions.
- State changes (stun, root, slow) must be replicated from the server and reflected consistently on client control.

## Feel checks

- Press each action many times; measure input-to-visible-response latency and look for dropped inputs.
- Jump from flat ground, slopes, moving platforms and ledges; check coyote and buffer windows.
- Dash in all directions relative to the camera; check tight spaces and corners.
- Test with high latency and low frame rate if possible; ensure buffered input still works and does not fire twice.
- Check first-person and third-person cameras if both exist; camera-relative movement must remain correct.

## Checklist

- [ ] Diagonal movement normalized; camera-relative direction correct.
- [ ] Jump mechanism not doubled by conflicting forces.
- [ ] Coyote time and jump buffer have explicit windows and edge rules.
- [ ] Landing recovery and state locks do not swallow valid inputs unexpectedly.
- [ ] Dash direction, collision, cooldown and cancel rules tested.
- [ ] Server validation matches client feel without false positives.
- [ ] No stuck states on slopes, corners, moving platforms or thin geometry.

## Provenance note

Adapted from GPL-3.0 ZeroScript camera/movement/physics material. See `LICENSE` and `NOTICE.md`.

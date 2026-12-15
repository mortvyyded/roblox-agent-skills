---
name: roblox-game-feel
description: "Use when judging or improving how a Roblox action feels: responsiveness, input buffering, hitstop, camera shake or offsets, easing, squash and stretch, impact cues, comfort settings and acceptance tests. Use when feedback feels flat, laggy or noisy; not for audio assets, VFX or UI layout."
license: GPL-3.0-only
---

# Roblox game feel

Game feel is the perception of responsiveness, weight and consequence around an action. It is not decoration added at the end: it shapes when the player presses, when they believe the action happened, and whether failures feel fair.

## When to use

- Players say an action feels stiff, floaty, laggy or unsatisfying.
- You are adding hit feedback, movement response, pickup or reward moments.
- You need to prove that a feel change helped instead of guessing.

## Start from the action timeline

For the action in question, write the timeline:

```text
input down → accepted? → start animation/SFX → gameplay effect → visible/audible feedback → recovery/end
```

Mark each segment in milliseconds or frames: input latency, wind-up, active window, recovery. Most "unresponsive" complaints come from long wind-up, input ignored during recovery, or feedback arriving after the server round trip.

- **Accept input early.** Buffer the next action during recovery or animation (for example a 100–200 ms buffer is a common range for action games; tune per genre). Drop or queue based on intent, not raw timing.
- **Anticipate or confirm locally, resolve on the server.** Play start feedback immediately; let the server decide the outcome, then reconcile. Never show a reward before the server grants it.
- **Keep the active window honest.** Visual and audio impact should land with the gameplay effect, not after it.
- **Recovery is part of feel.** Cancels, dodge-cancels and early-release windows make a system feel responsive when they are predictable.

## Feel ingredients

- **Hitstop / freeze frames:** briefly slowing or freezing the attacker/target at contact sells weight. Keep it very short (often a few frames to ~100 ms depending on impact strength), scale by impact, and never let it swallow input or stack unbounded from multi-hits. Use a scaled-time or pose-hold approach, not pausing the whole server.
- **Camera shake:** use trauma-based shake — events add trauma, shake magnitude is trauma squared (or similar curve), and trauma decays over time. Cap the sum so overlapping hits do not become nauseating. Respect reduced-motion settings; offer a shake intensity option.
- **Camera offset / FOV kick:** short, eased offsets or FOV pulses add punch; always return to the base smoothly and never leave the camera displaced after death, respawn or menu.
- **Squash, stretch and overshoot:** brief scale/pose offsets on impact, jump or pickup. Keep them short and eased (fast out, slower settle). Do not distort hitboxes, UI text or readable silhouettes.
- **Easing:** linear motion reads robotic; ease-in for wind-up and ease-out for settle. Use spring or damped curves for follow-through, but keep critical timing windows deterministic.
- **Impact cues:** combine sound, particle burst, flash, hit marker and slight target reaction at the same event. One strong cue beats five weak ones; avoid cue spam on every tick.
- **Reward moments:** short pause, scale pop, sound, readable text or number change. Make the reward legible and avoid covering combat.
- **Movement feel:** acceleration/deceleration curves, coyote time, jump buffering and landing recovery affect perceived responsiveness more than raw speed. Keep server validation in mind so client feel does not become an exploit.
- **Failure feel:** clear, quick feedback (shake, red vignette, sound) without punishing delays or noise overload.

## Comfort and accessibility

- Shake, flashing, motion and screen effects must be adjustable. Honor the platform reduced-motion preference where available.
- Avoid rapid full-screen flashes (photosensitivity risk) and excessive camera roll.
- Never make an effect the only signal; pair with audio or shape/state change.
- Test on a small screen: effects that fill a monitor can hide gameplay on a phone.

## Judging a feel change

1. Define the intended impression in observable terms ("the shot lands on the same frame as the flash; recovery allows a follow-up within X ms").
2. Record or measure a baseline: input-to-feedback delay, success/failure timing, key sequence behavior.
3. Change one ingredient.
4. Re-test the same sequence with the same settings and compare. Note what got better and what got worse.
5. Ask real players or use a small structured rating if possible; one developer's feel is not evidence of player perception.

Be skeptical of "juice" additions: if feedback hides state, adds latency or causes motion discomfort, it is a regression.

## Checklist

- [ ] Input latency and wind-up measured or observed; no dropped inputs during recovery.
- [ ] Local start feedback immediate; outcome feedback consistent with server authority.
- [ ] Hitstop short, bounded, not stackable without limit.
- [ ] Shake trauma-based with cap and user control.
- [ ] Camera and scale return to baseline after action, death, respawn and menu.
- [ ] Reduced-motion and flash limits respected.
- [ ] Effects readable on phone-sized screens.
- [ ] Before/after comparison recorded.

## Provenance note

This skill is a **mixed** work: game-feel principles adapted from GPL-3.0 ZeroScript `combat-vfx-gamefeel`, general feel guidance from Apache-2.0 `awesome-gamedev-agent-skills` (`game-feel`), and Roblox camera/animation context from MIT `roblox-brain`. It is not a clean-room rewrite. See `LICENSES/` and `NOTICE.md`.

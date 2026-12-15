---
name: roblox-vfx
description: "Use when creating, fixing or reviewing Roblox visual effects: ParticleEmitter and Emit bursts, beams, trails, highlights, impact effects, telegraphs, weather and ambient motion, effect lifecycle, pooling, cleanup and visual budgets. Not for audio or UI."
license: GPL-3.0-only
---

# Roblox VFX

Good effects communicate state, direction and impact. They are not the goal in themselves. Build an effect as a timed sequence owned by a system, with a clear start, peak, fade and cleanup.

## When to use

- Adding muzzle flashes, impacts, hit effects, explosions, trails, auras, weather or ambient motion.
- Effects are invisible, too bright, too noisy, stick around after death, or hurt frame rate.
- You need telegraphed attack warnings that remain readable in combat.

## Effect anatomy

1. **Trigger** — what starts it (server state change, client action, ambient timer). One owner.
2. **Spawn** — where it appears (part, attachment, world position, camera). Decide whether it follows a moving object or is fixed in world space.
3. **Body** — particles, beams, trails, highlights, meshes or a combination.
4. **Peak** — the moment of impact or read. Make it the brightest/largest beat.
5. **Fade** — short fade or emission stop, never a hard pop unless stylized.
6. **Cleanup** — stop emission, disconnect, destroy or return to pool. No permanent emitters for one-shot effects.

## Roblox building blocks

- **ParticleEmitter** must be parented to a `BasePart` or `Attachment` to render in the world. Set `Enabled` for continuous emission; when disabled, existing particles live out their `Lifetime`. Use `Emit(n)` for a deterministic one-shot burst instead of turning continuous `Rate` on briefly. Call `Clear()` to wipe live particles when cutting an effect. `Lifetime` is a `NumberRange`; modulation properties apply to live and future particles.
- **Beam** between two attachments, **Trail** between two attachments on a moving part, **Highlight** around an instance or model. Prefer these over dozens of parts or per-frame scripts.
- **TweenService** or property curves for mesh scale, transparency and color beats. Avoid creating new tweens every frame; reuse or yield and clean up.
- **BillboardGui / SurfaceGui** for stylized flashes or decals, kept small and pooled.
- **Light** for local flashes; a short-lived light is cheaper than many persistent ones. Avoid stacking shadow-casting lights.

## Telegraphs and readability

- A telegraph shows what is about to happen and where. Use a clear ground shape or directed beam that appears before the hit, with timing that matches the actual active window. Do not fake a telegraph that ends before or after the damage.
- Keep the telegraph color/shape distinct from friendly effects and background hazards. Test with multiple players and effects on screen.
- Color alone is not enough; add shape, motion or pattern.
- Enemy effects and friendly effects should not be confused at a glance.

## Lifecycle and ownership

- Server-owned world effects (explosions, area telegraphs) are created on the server or replicated as state; local-only flourish is created on clients.
- Parent one-shot effects to a dedicated container and destroy them when done. Track connections and disconnects on teardown, respawn and player removal.
- If pooling, reset all state when reusing an emitter: position, color, transparency, rate, enabled, attached state. Stale state causes ghost effects.
- Client-local effects must respect reduced-motion preferences; provide intensity options for flashes and shake.

## Visual budget

- Live particle count ≈ `Rate × Lifetime` (plus bursts). Lower either factor to cut cost. Large, bright, transparent particles consume fill rate; cap them for mobile.
- Stop emitting when the effect is off-screen, far away or covered by a menu.
- Avoid per-frame scripts for simple motion; let particle solvers and tweens do the work.
- Check on a mid-range phone profile, not only on a desktop. Note the active effect count in performance reports.

## Checklist

- [ ] Trigger owner and spawn location are unambiguous.
- [ ] One-shot effects clean up; emitters disabled and destroyed or reset.
- [ ] Telegraph timing matches the damage window.
- [ ] Effect color and shape remain readable over backgrounds and with other effects active.
- [ ] Reduced motion and intensity options respected.
- [ ] Particle counts and fill rate acceptable on mobile.
- [ ] No leaked attachments, lights, connections or pooled state.

## Provenance note

Adapted from GPL-3.0 ZeroScript combat/VFX guidance and lighting/atmosphere material; Roblox ParticleEmitter behavior was checked against Creator Documentation. See `LICENSE` and `NOTICE.md`.

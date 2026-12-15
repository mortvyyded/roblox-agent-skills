---
name: roblox-world-design
description: "Use when planning or reviewing Roblox places and levels: layout, landmarks, routes, cover, sightlines, navigation, scale, collision and readability of lighting, fog and atmosphere. Covers greyboxing, blockouts, zone identity and traversal tests."
license: GPL-3.0-only
---

# Roblox world design

A level is a sequence of decisions the player makes in space. Plan the route, landmarks, sightlines and points of interest before detailing, and build a greybox first so scale, navigation and collision can be tested cheaply.

## When to use

- Planning a new zone, arena, hub or traversal path.
- Players get lost, skip content, feel a space is cramped or empty, or collide with invisible walls.
- You need to lay out cover, vantage points, lighting or fog for readability.

## Plan before geometry

1. **State the experience goal** for the space: fight, explore, social hub, race, reward reveal, stealth. Different goals need different density and sightlines.
2. **Define the route.** Entry, first decision, main path, optional branches, goal and exit. Mark where the player should look next.
3. **Place landmarks** visible from multiple points so players can orient without a minimap. Use silhouette, height, color, light or sound — not text labels alone.
4. **Control sightlines.** What the player sees from spawn sets expectations. Hide the goal until the reveal moment, show a shortcut before it is usable, or open a vista at a decision point.
5. **Decide cover and danger.** For combat, give cover at intervals along the approach, with clear risk for crossing open ground and at least two viable routes where possible.
6. **Sketch a scale plan.** Roblox characters are roughly 5 studs tall in the default R6/R15 scale. Doorways, corridors, stairs, jump gaps and ledges must fit that scale with margin.

## Greybox first

- Use simple labeled parts: floors, walls, ramps, cover, spawn, path markers, zone boundary. Keep collision simple and intentional.
- Walk the space: test every route with actual movement (walk, sprint, jump, dash if movement allows). Check that the intended jump is comfortable, not frame-perfect.
- Test from the player's camera, not only from above. Check what a phone camera sees, since narrow FOV or small screens hide peripheral cues.
- Mark clear walls with collision and non-collision decoration; never rely on an invisible barrier where a visible wall would communicate better.
- Lock scale and layout before art passes. Once detailed art is placed, move the greybox problem earlier, not later.

## Readability: lighting, fog and atmosphere

- Light guides the eye: brighten the path or goal, keep background contrast lower than the play space. Avoid uniform brightness where everything competes.
- Fog and atmosphere create depth and mood, but they also hide hazards and reduce view distance. Test gameplay-critical sightlines with fog enabled at the intended density.
- Ensure characters and interactive objects separate from the background by value and color, not only hue. Check in bright and dark areas of the level.
- Zone identity can change through palette, silhouettes, props and ambient light, but keep navigation cues consistent across zones.
- Indoor spaces need enough fill light for navigation; avoid pure black shadows where enemies or ledges become invisible.

## Performance-aware layout

- Fewer, larger, well-placed pieces beat dense clutter everywhere. Keep detail near paths and vantage points; simplify far-background geometry.
- Use occlusion and streaming to your advantage: corridors, turns and doors hide what is behind them.
- Lights and shadows are expensive. Prefer fewer purposeful lights, and avoid many overlapping shadow-casting lights on mobile.

## Review checklist

- [ ] Entry point communicates where to go next within a few seconds.
- [ ] Landmark visible; player can describe the way back.
- [ ] Main route, optional branches and exit traversable with normal movement.
- [ ] Jump gaps and stairs tested at character scale; no accidental stuck spots.
- [ ] Cover, sightlines and flanking options fit the encounter goal.
- [ ] Invisible walls replaced by readable boundaries where possible.
- [ ] Fog and lighting preserve gameplay-critical visibility.
- [ ] Collision matches visuals; decoration does not block movement unintentionally.
- [ ] Mobile screen view tested.

## References

- [Blockout and traversal review sheet](references/blockout-review.md) — use when building or reviewing a greybox.

## Provenance note

Adapted from GPL-3.0 ZeroScript `building-architecture`, `maps-biomes-atmosphere` and lighting/atmosphere material. See `LICENSE` and `NOTICE.md`.

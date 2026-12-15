---
name: roblox-npc-ai
description: "Use when designing or debugging Roblox NPC behavior: state machines, pathfinding, target acquisition, line-of-sight, chase, recovery, stuck handling, telegraphs, spawn and despawn, and server-side target validation."
license: GPL-3.0-only
---

# Roblox NPC AI

NPC behavior should be a small, readable state machine driven by perception and timers, with movement and pathfinding treated as unreliable services that can fail and need recovery.

## When to use

- Designing enemy, ally, guard or ambient NPC behavior.
- NPCs stand still, walk through walls, chase impossible targets, get stuck or never forget a player.
- You need fair telegraphs and server-authoritative hits.

## State machine first

Define states and transitions explicitly, for example:

```text
Idle → Alert (heard/saw target) → Chase → Attack (wind-up → active → recovery) → Chase
                                  ↘ Search → Idle
Any → Stagger/Stunned → previous or Chase
Any → Dead/Despawn
```

For each state write: entry condition, movement, what it checks every tick, exit conditions, timeout. Keep per-NPC state data-driven; do not spread flags across many scripts. Avoid switching state every frame: add hysteresis and minimum dwell times so NPCs do not flicker between states.

## Perception and targets

- Use a vision cone (distance + angle + optional raycast line of sight) and a hearing/aggro radius. Re-check line of sight at a throttled rate, not every frame for every NPC.
- Target priority should be explicit (nearest, most recent attacker, objective holder). Remember the last known position and investigate it when sight is lost; do not magically track an unseen player forever.
- Validate targets on the server: type-check the target object (it may be a simplified table or a character wrapper), check it is alive and eligible, and never trust a client-supplied target id.
- When a target dies or leaves, clear references and return to search/idle cleanly.

## Pathfinding and movement

- Use `PathfindingService` for routes around static geometry; compute a path when the goal moves meaningfully or periodically, not every frame. Handle `Path.Status` (success, no path, partial/closest reachable) and recompute on failure.
- Follow waypoints with a small acceptance radius; move with a Humanoid or physics controller appropriate to the NPC. Monitor actual movement and stuck conditions (progress over a time window), not just "did the code call MoveTo".
- If a path fails, try a fallback: partial path, direct steering if close, wait/retry, or return to spawn. Never let an NPC sprint into a wall forever.
- Avoid pushing the NPC's physics position directly every frame while also using humanoid movement; choose one movement authority. If using physics movement, check platform constraints and collision.

## Attacks and fairness

- Server owns damage, cooldown, range and target validity. The client only animates and shows telegraphs.
- Telegraph before an attack: a visible cue whose timing matches the wind-up, then the active window, then recovery. Players need time to react; tune against actual latency.
- Validate distance and line of sight at the moment of the hit, not only at attack start.
- Limit attack concurrency: one active attack per NPC, and a cap on how many NPCs can attack one player simultaneously if fairness requires it.
- Do not let NPCs hit through walls or across unintended vertical distances.

## Spawning and cleanup

- Spawn from a controlled spawner with caps and staggered timing. Despawn removed or dead NPCs; clean up paths, connections, prompts, attachments and models.
- Pooling is possible but reset all state; a stale target or attack timer on a reused NPC is a bug.
- Bound the number of active NPCs by design and verify performance with the intended crowd size.
- If an NPC is replicated, decide which parts are server-owned and what clients simulate locally. Do not let client animation state decide outcomes.

## Debug checklist

- [ ] Every state has entry/exit and timeout conditions.
- [ ] Target lost → search → idle works; no permanent omniscience.
- [ ] Path failure and stuck recovery paths exist and are exercised.
- [ ] Server validates range, line of sight, target eligibility and cooldown.
- [ ] Telegraph timing matches the active window.
- [ ] Attack concurrency capped.
- [ ] Dead/despawned NPCs release connections and references.
- [ ] Crowd performance checked at the intended cap.

## Provenance note

Adapted from GPL-3.0 ZeroScript NPC AI/pathfinding material. See `LICENSE` and `NOTICE.md`.

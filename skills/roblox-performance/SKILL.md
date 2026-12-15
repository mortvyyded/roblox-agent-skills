---
name: roblox-performance
description: "Use when measuring or optimizing Roblox performance: frame time, scripting, GPU, physics, network, memory, load time and profiler evidence; set a budget, profile the bottleneck, change one thing, re-measure and report p50 and p95. Not for correctness or gameplay feel."
license: GPL-3.0-only
---

# Roblox performance

Performance work starts with a budget and a measurement, not with an optimization. On Roblox, the same place can behave very differently on a desktop, a mid-range phone and a console, so a change is only proven on the profile it was measured on.

## When to use

- The experience stutters, responds slowly, loads slowly or uses too much memory.
- You must justify or revert an optimization with before/after data.
- You are adding particles, NPCs, physics, streaming or many remote calls and need a cost check.

## Workflow

1. **Set the budget.** Agree on the target: frame time (for example 16.7 ms for 60 fps or 33.3 ms for 30 fps), memory, load time, network bytes or a gameplay threshold. State the target device class and mode (Play client, server, editor).
2. **Measure a baseline.** Record frame time distribution (median and slowest 5%), script time, render/GPU time, physics, memory and network where relevant. Use Studio's performance tools (MicroProfiler, statistics/performance stats, memory breakdown) or in-game telemetry. One sample is not a baseline; collect enough frames/seconds and note noise.
3. **Find the bottleneck.** Separate CPU script, CPU physics, GPU/render, memory/GC, network and load. Only optimize what dominates. Fixing a 1 ms cost while a 20 ms one remains is wasted effort.
4. **Change one thing.** State the hypothesis ("these emitters allocate too many particles per burst") and make the smallest change that tests it.
5. **Re-measure identically.** Same device/profile, same scene, same duration. Report before/after and variance.
6. **Keep or revert.** Keep only improvements that are visible in the data and do not break behavior. Document the trade-off.

## Common costs and fixes

- **Scripts:** per-frame loops doing work every frame; polling instead of events; allocating tables/strings in hot loops; repeated searches through the DataModel (`FindFirstChild`, recursive scans) on every tick. Cache references, drive updates by events, decouple heavy logic from render frame rate.
- **Instances and rendering:** many unique parts and materials, high transparency, unanchored clutter, huge textures, expensive lights and shadows. Merge static geometry where sensible, cut invisible or tiny distant detail, set streaming and detail levels deliberately, reduce overdraw.
- **Particles and effects:** high `Rate` and `Lifetime` multiply the live particle count; large bright particles cost fill rate; effects left `Enabled` forever even when invisible. Stop emission when not visible, cap counts, destroy after use.
- **Physics:** too many moving/unconstrained parts, dense collisions, frequent `Anchored` toggles, high-frequency position writes. Simplify collision groups, anchor what does not move, avoid per-frame physics instantiation.
- **Networking:** high-frequency remotes, large replicated tables, per-part property replication. Batch updates, send deltas, lower rate for non-critical data, keep server-side state compact.
- **Memory and GC:** large persistent tables, leaks from connections and instances never disconnected/destroyed, unbounded histories. Disconnect on cleanup, pool temporary effects, reuse where safe but reset pooled state.
- **Load time:** preloading large assets eagerly, many awaits in series, blocking first frame. Load critical assets first and defer the rest; measure time to first interactive frame.

## Measuring notes

- Studio Play on a developer machine is not a phone. Use device emulation or real device testing when the claim is about mobile; state which one you used.
- Report distribution, not just averages. Slow frames matter more than the mean.
- Collect console errors/warnings during the run; an error spam can itself be the performance problem.
- For timing claims, state the sampling method and whether timestamps come from the same clock.
- Record the scene state: how many players, NPCs, effects and objects were active.

## Report template

```text
Budget:
Device/profile:
Baseline: p50 / p95 frame time, dominant cost, sample size
Change:
After: p50 / p95, dominant cost, sample size
Conclusion: improved / no measurable change / worse / blocked
Limits:
```

## Provenance note

This skill is a **mixed** work drawing on GPL-3.0 ZeroScript performance guidance, MIT `roblox-brain` `roblox-performance`, and Apache-2.0 `awesome-gamedev-agent-skills` performance-optimization. The measurement-first workflow is shared across these sources; wording is adapted, not clean-room. See `LICENSES/` and `NOTICE.md`.

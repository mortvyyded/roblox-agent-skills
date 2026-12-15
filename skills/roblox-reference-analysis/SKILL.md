---
name: roblox-reference-analysis
description: "Use when studying Roblox games or references to inform original design: separate observation from inference, extract mechanics and patterns, compare options, and turn findings into original specs, prototypes and measurable checks without copying assets or levels."
license: GPL-3.0-only
---

# Reference analysis

Studying a reference is useful when it produces **design knowledge**, not copied content. Separate what you observed from what you inferred, and turn findings into original options with trade-offs.

## When to use

- A task says "make it feel like this game" or "study how this experience works".
- You need to analyze a feature, loop or presentation and propose original designs.
- You must avoid copying protected assets, level layouts, names or text.

## Method

1. **Define the question.** "How does this game communicate progress?" or "Why does this encounter feel tense?" Avoid open-ended "analyze everything".
2. **Observe only what is verifiable.** Record concrete moments: what the player did, what changed on screen, timing, controls, feedback, constraints. Mark platform, version, device and date if relevant since live games change.
3. **Separate observation from inference.** Use a two-column format: `Observed` versus `Inferred purpose`. State confidence when guessing intent.
4. **Extract the pattern, not the content.** Patterns are systems: "short risk/reward loop with escalating cost", "telegraph then punish", "hub with visible destination". Content is specific art, names, level geometry, dialog, audio and exact values.
5. **Compare alternatives.** Give at least two original ways to achieve the same design goal with different costs and risks.
6. **Propose an original design** that fits your game's own pillars, constraints and audience. Define measurable acceptance checks.

## Originality boundaries

Never reproduce from a reference:

- assets, models, textures, animations, sounds, music or UI art;
- level layouts, map geometry or encounter placements copied one-to-one;
- names, lore, dialog, item stats or distinctive visual identities;
- code obtained by decompiling or extracting client-served scripts.

Allowed: learning genre conventions, understanding system structures at a conceptual level, measuring player-facing timing to understand design intent, and citing public design talks or documentation.

If a reference is itself an open-source project, follow its license and attribution rules. If it is a commercial game, treat everything as observation for study, not as a content source.

## From findings to spec

A useful output contains:

- **Observations table:** moments and measurable behaviors.
- **Inferences with confidence:** why those moments may work.
- **Adopt / adapt / reject:** what fits your game's goals and constraints, and what conflicts with them.
- **Original proposal:** mechanics, feedback, pacing and content independent of the reference.
- **Validation plan:** prototype question, metric or playtest task that can fail and change the decision.

Keep it compact. A long description of what happens in a reference is less valuable than one testable design decision.

## Roblox-specific notes

- Roblox capabilities shape what is practical: client-server replication, streaming, mobile input, avatar rigs and community assets. Note where a reference relies on mechanics that need different Roblox-side validation or may be cheated.
- First check whether an official Roblox sample or open template offers a legitimate starting point; if so, record its license and reuse terms rather than rebuilding from observation.
- Do not copy scripts from a running experience or published place. Capture only behavior descriptions, your own notes and screenshots you are allowed to use for research.

## Checklist

- [ ] Question is narrow and answerable.
- [ ] Observation and inference are separated; confidence stated.
- [ ] No copied assets, layouts, names or text in the output.
- [ ] At least two original options considered with trade-offs.
- [ ] Proposed design has measurable acceptance checks.
- [ ] Reference dates and platform conditions recorded.

## Provenance note

Adapted from GPL-3.0 ZeroScript game recreation/analysis material, reframed around observation vs inference and original design options. See `LICENSE` and `NOTICE.md`.

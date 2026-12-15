---
name: roblox-verification
description: "Use when verifying or reporting whether a Roblox change actually works: choose a test mode, gather logs and a readable frame, classify the result as passed, partial, blocked, not tested or unsupported, and clean up the test session. Not for implementing the feature or choosing a specific Roblox API."
license: GPL-3.0-only
---

# Roblox verification

Verification answers a narrow question: **what was exercised, under which conditions, and what evidence exists?** It is not the same as reading the source, running a syntax check, or trusting an earlier summary.

This skill is independent. Use it alongside a domain skill (UI, audio, performance, gameplay) when you need a defensible pass/fail result.

## When to use

- You changed a place, script, asset, setting or input flow and must state whether it works.
- A report claims "tested", "fixed" or "works" without naming mode, evidence or observed behavior.
- You need to separate a product defect from a broken test setup.
- You must close a test session and report residual risk.

Skip it for static editing, file-only refactors, or questions that cannot be tested in the available environment.

## Core method

1. **State the claim first.** Write one sentence: "After X, doing Y in mode Z produces W." If it has several parts, split into separate claims.
2. **Name the environment.** Place or experience, Studio or live server, Edit/Play/Server/Client context, device or input profile, and relevant feature flags. Never imply one environment proves another.
3. **Choose the smallest test that can falsify the claim.**
   - Edit mode: static hierarchy, properties, geometry, script source presence.
   - Play/Client: player-visible behavior, input, UI, local effects, camera.
   - Server: authority, DataStore, receipts, replication, persistence.
   - Multi-client or live: only when single-client evidence cannot establish the claim.
4. **Observe directly.** Read console output and the live value or frame that the claim depends on. A clean console is not proof of behavior; a screenshot is not proof of server state.
5. **Classify the result.** Use one of the outcome labels below and attach evidence.
6. **Clean up.** Restore the camera, HUD, test flags, sandbox state and test data. Close Play or the test server when done.

## Outcome labels

| Label | Meaning |
|---|---|
| **Passed** | The stated claim was observed in the named environment, with direct evidence. |
| **Partial** | Part of the claim passed; the rest is untested or failed. State both parts. |
| **Failed** | The observed result contradicts the claim. Include the exact error or value. |
| **Blocked** | The test could not run: tooling, permissions, missing setup, crashed session. |
| **Not tested** | No attempt was made, or the environment cannot exercise the claim. |
| **Unsupported** | The platform/API does not provide the behavior being claimed. |

Do not silently upgrade "not tested" to "passed". Do not downgrade a reproducible failure to "blocked".

## Evidence rules

- Capture **exact** error text, property values, timing thresholds and instance paths. Paraphrased logs are not evidence.
- Prefer one decisive measurement over a pile of screenshots. For dynamic behavior, record the frame, timestamp or sampled values.
- Distinguish **product evidence** (the changed behavior) from **infrastructure evidence** (the test harness worked). A successful tool call is not a passed feature test.
- For Luau error claims, apply the reference's error-evidence rules: server and client scope, boot errors, time window, multiplicity, history eviction, and the fact that calling a handler directly does not prove the real user path.
- If a measurement is noisy or below detection resolution, say so and treat it as inconclusive, not passed.
- Do not present experiments on a private or internal codebase as validation of a public or general-purpose release. Label the environment honestly.

## Reporting template

```text
Claim:
Environment:
Test:
Observed:
Evidence:
Result: Passed | Partial | Failed | Blocked | Not tested | Unsupported
Limits / residual risk:
Cleanup:
```

Keep the report shorter than the evidence it summarizes, but never omit a failure, a skipped check or a caveat that changes the conclusion.

## Common traps

- Testing only the happy path and reporting the feature as complete.
- Using stale console output from an earlier session.
- Treating a successful script load as proof that a UI frame, audio cue or persistence write occurred.
- Changing several variables before one test and attributing the result to the wrong one.
- Leaving test cheats, debug overlays, modified camera state or test saves enabled.
- Reporting pass rates without sample size or success criteria.

## Provenance note

The verification-ladder pattern in this skill draws on the Apache-2.0 `roblox-studio-workflow` skill from `awesome-gamedev-agent-skills` (Copyright 2026 Abhishek Barali and contributors). Evidence classification and reporting structure are GPL-3.0-only additions to this derivative/combined work. See `LICENSES/` and `NOTICE.md` in this directory. This skill is **not** a clean-room rewrite of any licensed skill.

## References

- [Evidence, test modes and report examples](references/evidence-and-reporting.md) — use when designing a test matrix or writing a verification report.

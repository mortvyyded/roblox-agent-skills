# Evidence, test modes and report examples

## Test-mode selection

| Claim type | Minimum mode | Stronger evidence |
|---|---|---|
| Asset, hierarchy or property exists | Edit | Live query in Play |
| Player sees or hears something | Play client | Frame capture plus measured value |
| Input, focus or camera behavior | Play client with target input profile | Repeat with another profile |
| Server authority, reward, purchase or save | Play server, or live test server | Restart/rejoin and read back persisted value |
| Multi-client replication | Server with multiple clients | Two-client observation at the same timestamp |
| Performance budget | Profiling on target device/profile | Before/after distribution, not one sample |

## Luau error evidence

"No errors" is a claim about a specific scope and time window, not a property of the whole place.

- **Scope:** errors are observed per DataModel. A server error does not appear in a client's output, and an error on one client does not prove another client or the server failed. State whether the evidence is server, a specific client, or both; if the claim depends on both, capture both.
- **Boot errors:** errors during startup, module require, asset or character loading can precede any test action and still invalidate the run. Capture from before the place starts or from the earliest available point, and restart to reproduce boot failures; subscribing only after startup misses them.
- **Time window:** record when the action under test starts and ends, and only count lines inside that window. Use one clock (or captured log offsets) for both action and log times; state the granularity. An error outside the window may be unrelated, but never hide an error just because it is inconvenient.
- **Multiplicity:** report unique problem and occurrence count. A repeated error deserves a count; a single line is not proof the fault is intermittent or harmless. Separately name any expected warnings and why they are expected instead of dropping warnings silently.
- **History eviction:** console/log history is bounded and older lines can be overwritten before you read them. Drain or capture output continuously or record the buffer's start and size. If lines may have been evicted, the run is incomplete evidence; do not report "no errors" from a truncated window.
- **Direct handler calls:** invoking a remote handler, module function or callback directly can prove that function's behavior only. It does not prove the real user path (input, focus, character spawn, UI wiring, replication or boot order). Exercise the normal entry point, or label the result as a direct-call unit check with that limit stated.

## Failure triage

When a test fails, classify the failure before reporting it:

1. **Setup failure** — wrong place, mode, unloaded character, missing remote, stale session. Fix the setup, rerun, then report.
2. **Test failure** — wrong assumption in the assertion, ambiguous observation, race in the harness. Fix the test, not the product.
3. **Product failure** — reproducible contradiction of the claim. Capture the smallest reliable reproduction.
4. **Unknown** — cannot distinguish. Report **Blocked** or **Not tested** with what is missing.

Never retry until green without recording why earlier runs differed.

## Multiple observations

- Repeat dynamic measurements at least three times; report the distribution or range, not only the best run.
- If a threshold sits inside the noise band, the result is inconclusive.
- For timing, record start event, end event and sampling method. Do not subtract timestamps from different clocks without justification.
- For visual evidence, make sure the frame is readable (not black, not covered by a debug panel) and shows the claimed state.

## Worked report: UI on mobile

```text
Claim: After the HUD change, the 360x640 layout keeps the action button inside the viewport and focus moves to the first menu item when the menu opens.
Environment: Test place, Play client, touch profile.
Test: Open menu at 360x640, capture layout geometry, press gamepad/emulated focus navigation, close menu.
Observed: Action button rect inside viewport; focus target was nil on first open, then item 1 after the fix.
Evidence: layout rects before/after; console shows no errors; frame capture.
Result: Partial (layout passed, focus initially failed and was fixed, re-tested once).
Limits: Not tested on a physical phone; gamepad focus tested with one profile.
Cleanup: Menu closed, test resolution restored, Play stopped.
```

## Worked report: DataStore write

```text
Claim: Completing a purchase grants the item once and survives a rejoin.
Environment: Play server with test DataStore; one client.
Test: Fire the purchase path twice with the same receipt id; read the saved value; stop and rejoin.
Observed: First call granted the item and saved the receipt id; second call returned already-processed without a second grant; rejoin showed one item.
Evidence: server log lines with receipt id and saved flag; DataStore read after rejoin.
Result: Passed.
Limits: Single server only; cross-server session locking not exercised.
Cleanup: Test save key removed; test product flag disabled.
```

## Worked report: blocked performance claim

```text
Claim: The effect adds less than 1 ms to frame time on mobile.
Environment: Desktop Play client only; device emulation unavailable.
Test: Attempted to profile with 10 emitters active.
Observed: Desktop frame time measured, but no mobile device or target profile was available.
Evidence: desktop samples only; tool error naming the missing profile.
Result: Blocked (mobile claim); desktop observation recorded separately.
Limits: Do not generalize desktop numbers to mobile.
Cleanup: Emitters disabled, Play stopped.
```

## Test hygiene checklist

- [ ] One claim and one environment per report.
- [ ] Baseline and after-change evidence use the same setup.
- [ ] Console read after the final action, not only at startup.
- [ ] Dynamic value measured, not inferred from code.
- [ ] Test session closed; temporary flags and objects removed.
- [ ] Report states what was not tested and why.

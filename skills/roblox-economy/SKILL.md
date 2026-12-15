---
name: roblox-economy
description: "Use when designing, tuning or auditing Roblox game economy: rewards, prices, sinks, sources, progression pacing, first-time versus repeat rewards, currency flows, telemetry and test scenarios for shortage, repeat and success. Not for DataStore implementation or UI."
license: GPL-3.0-only
---

# Roblox economy and progression

An economy is a set of sources, sinks and conversion rates that shape what players do over time. Tune it with intent: define the target experience, state the numbers, then test whether players actually reach them.

## When to use

- Adding a currency, reward, price, shop item or progression track.
- Players run out of money, get rich too fast, or ignore a reward.
- You need to audit whether a reward is granted once, repeatedly or exploitably.
- You must explain a price or pacing change with evidence.

## Model the flow

Write the loop explicitly before changing numbers:

```text
sources (where currency or items come from)
  → holding (wallet, inventory, bank)
  → sinks (where they leave: prices, upgrades, fees, consumables)
  → goals (what players spend toward: power, cosmetic, convenience, status)
```

For each source and sink record: trigger, amount, cooldown/limit, first-time or repeat, who can trigger it, and how it is logged.

- Every currency needs at least one meaningful sink and one intended goal.
- First-time rewards and repeat rewards are different tools: front-loading helps onboarding; repeat rewards sustain the loop. Do not pay the onboarding bonus on every completion.
- Watch inflation: if sources outpace sinks, prices lose meaning. Watch starvation: if sinks arrive before income, players stall.

## Pricing and pacing

- Start from a target: "a typical player buys the first upgrade after N sessions" or "the second tier costs about X minutes of play." Set numbers to hit that target, then test.
- Use bands or tiers rather than one-off numbers. Make each tier a clear step in power, time or choice.
- Avoid dominant options: if one purchase is always better per unit cost, others are dead. Check value per currency across the shop.
- Account for risk and skill: a high-payout activity must cost time, risk or preparation.
- Monetization with Robux is a separate layer. Do not mix paid currency and earned currency without a clear conversion and legal/product check. Keep real-money purchases deterministic in what they grant unless the product is explicitly a randomized item and follows platform rules.

## Rewards and anti-abuse

- Grant rewards on the server only, after validating the action and its preconditions.
- Make one-time grants idempotent: track a completion or claim id so a retry, reconnect or duplicate remote cannot pay twice.
- Define caps: per action, per session, per day. Prefer soft caps (diminishing returns) where hard caps feel punishing.
- Validate repeatable loops against the fastest possible player, not the average one.
- Separate "reward calculation" (shared or server rule) from "grant and persist" (server authoritative).

## Telemetry and audit

Log each movement with player id, currency or item, amount, source/sink reason, timestamp and resulting balance. Sample if volume is high, but never sample purchases or one-time grants.

Questions telemetry should answer:

- What is the median and spread of currency over time?
- Which sinks are used and which are ignored?
- Where do players stall or stop progressing?
- Is any source producing more than designed per player-hour?
- Do one-time rewards ever pay twice?

## Test scenarios

For each change define a baseline and at least these scenarios:

1. **Shortage** — player cannot afford the next step. Verify guidance or alternate path exists.
2. **Repeat** — complete the action twice. Verify first-time and repeat payouts are correct and not duplicated.
3. **Success** — player reaches the target purchase within the intended time.
4. **Exploit** — fastest or spammed action does not exceed the intended rate.
5. **Failure** — failed action or interrupted save does not grant or remove value incorrectly.

Simulate with a simple table or spreadsheet of actions per session before running playtests. Report numbers as estimates with assumptions, not as measured player behavior.

## Balance changes

- Change one variable group at a time and record why.
- Keep old tuning in version control; do not overwrite the only copy.
- Re-check the whole loop after a change: a price cut can make a reward farm optimal or an upgrade trivial.
- Prefer tuning data over code changes. Keep constants in one config module and read them through one accessor so client previews and server grants agree.

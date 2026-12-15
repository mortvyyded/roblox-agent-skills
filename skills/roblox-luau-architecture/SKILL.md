---
name: roblox-luau-architecture
description: "Use when designing or reviewing Roblox server-client architecture: module boundaries, boot order, remote contracts, validation, ownership, save migrations and teardown. Covers server authority, replicated state, async work and Luau module structure in Roblox experiences."
license: GPL-3.0-only
---

# Roblox Luau architecture

Architecture exists to make behavior predictable under latency, multiple players and partial failure. In Roblox, the client is untrusted and can be modified; the server owns outcomes. Design boundaries so the client asks for intent and the server decides what happens.

## When to use

- Adding a new system, remote, state container or module to a Roblox experience.
- Reviewing code for server-authority gaps, circular dependencies or boot-order hazards.
- Planning a save migration or a change to replicated data.
- A feature works in one player's test but breaks with latency, multiple clients or restarts.

## Default architecture

- **Server authority.** Validate every remote argument on the server: type, range, ownership, state preconditions and rate. Never trust a client-sent price, reward, position (for movement checks use server physics/state), cooldown claim or inventory count.
- **Client intent, not client outcomes.** Remote names describe intent (`RequestCraft`, `UseAbility`); the server computes results and replicates state.
- **Few, typed remotes.** Use dedicated remotes per domain or a narrow action dispatcher with an explicit schema. Keep the wire contract in one shared module used by both sides.
- **Startup order.** Load configuration first, then shared pure modules, then server services, then the main bootstrap that exposes remotes. A module loaded before the bootstrap must create its own container if it needs one instead of waiting for a dependency that does not exist yet.
- **Lifecycle.** Every loop, connection, tween and task a module starts must have an owner and a teardown path for player removal, character respawn or system shutdown.

## Module design

- Keep shared modules **pure** where possible: data, rules and computations with no DataModel side effects. Server and client can both require them.
- Keep services behind a small public API. Avoid deep cross-service calls and circular requires; if two modules need each other, extract the shared part.
- Prefer dependency injection or explicit init functions over hidden global state.
- Do not create a new module instance accidentally in Roblox: `require` may return a fresh instance across different environments or loader paths. Share state through a single well-known module or replicated value, not side channels.
- Keep configuration in dedicated data modules, not scattered literals. Read tuning through one accessor so client and server agree.

## Remote contracts

For each remote document:

1. Direction (client→server or server→client).
2. Arguments and types.
3. Preconditions and validation.
4. What the server changes and what it sends back.
5. Rate limit or deduplication rule.
6. Failure responses (silent drop, explicit rejection, retryable error).

Validate ownership: does this player control the character, item, slot or zone being affected? Validate state: is the action legal right now? Validate rate: can a modified client spam this? Never throw uncaught errors on bad input; reject safely and optionally log a sampled warning.

## Replication and state

- Replicate only what clients need to render. Keep authoritative records on the server.
- For tables crossing the remote boundary, validate shape and size; do not serialize arbitrary instances or functions.
- Use RemoteEvents/Functions for events and requests; use replicated instances or attributes for continuously changing state clients read every frame.
- Remember that RemoteFunction can yield indefinitely if the client never returns; prefer RemoteEvent request/response with timeouts for gameplay-critical flows.

## Data and migrations

- Saved tables must remain hole-free and stable in key types. Treat field names as a schema.
- Change saved shape through a one-time migration on player load, guarded by a version field. Never rewrite an existing field's meaning silently.
- Preserve IDs and values players own. If a migration cannot complete, fail safe rather than overwrite with defaults.
- Keep migrations idempotent so a retry after a crash does not duplicate grants.

## Review checklist

- [ ] Can a modified client request an illegal reward, cooldown skip or item use? Is it rejected?
- [ ] Does any server module wait for a remote container that may not exist yet?
- [ ] Are there circular requires or duplicated module instances?
- [ ] Is the player-owned state saved through a single authoritative path?
- [ ] Does every connection and loop disconnect on player removal?
- [ ] Does the client have enough replicated state to render without trusting local guesses?
- [ ] Are async calls guarded against failure and teardown races?
- [ ] Is the tuning value available to both sides through one source?

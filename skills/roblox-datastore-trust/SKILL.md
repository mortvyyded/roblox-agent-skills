---
name: roblox-datastore-trust
description: "Use when changing or auditing Roblox DataStore persistence: player saves, load and save failures, session locks, migrations, developer product receipts, one-time purchase deduplication, trades and server-trust boundaries. Not for economy balance or UI design."
license: GPL-3.0-only
---

# DataStore and server trust

Roblox DataStore calls are server-only and can fail, retry, or be served from cache. Another server can overwrite a player's save. Treat each write as a transaction that must survive crashes, retries and rejoins.

## When to use

Player save shapes, purchases and receipts, trading, ownership, lost progress, duplicate rewards, stale data after rejoin, retries, session locking, fencing and migrations.

## DataStoreKeyInfo and version metadata

- `GetAsync`, `UpdateAsync`, `RemoveAsync`, `GetVersionAsync` and `GetVersionAtTimeAsync` return the value and `DataStoreKeyInfo` (`CreatedTime`, `UpdatedTime`, `Version`, `GetMetadata()`, `GetUserIds()`). Roblox docs conflict on whether `IncrementAsync` returns key info; verify, do not rely on it. `SetAsync` returns a version ID. Ordered stores lack versioning/metadata.
- An `UpdateAsync` callback gets `(currentValue, keyInfo)` and returns the new value plus optional userIds/metadata. With `keyInfo`, return its `GetUserIds()` and `GetMetadata()` unless replacing them; otherwise existing values are cleared. On a nil `keyInfo` (including a new key), nothing stored to preserve; pass explicit userIds/metadata if needed. Callback must be pure, non-yielding; `nil` cancels the write.
- Metadata/user IDs are writer-supplied annotations, not authenticated ownership or authorization.

## Save model

1. **One authoritative record per player.** Prefer one key with a few top-level sections over many keys. Use a stable pattern (for example `User_<UserId>`).
2. **Load once, keep in memory, save periodically and at exit.** Do not read DataStore on every action. Flush with a small stagger, on meaningful progress, on removal and on shutdown.
3. **Shape guard.** Validate table types, unknown versions, missing fields, hole-free arrays. Never replace a valid save with defaults because a load returned corrupt or empty data. Distinguish "new player" from "load failed".
4. **Version and migrate.** Store a schema version. Run idempotent migrations on load, write back once, and bump the version when a field changes meaning. Preserve owned values unless a migration transforms them.

## Write semantics

### Atomicity and unknown outcomes

- `UpdateAsync` is an atomic read-modify-write **for one key**: if another server changed the key between read and write, the callback reruns on the latest value until it commits or returns `nil`.
- **One key is not a transaction across keys.** Different keys can be observed in different versions after a crash. For multi-key changes, persist a recoverable transaction record with explicit states and make each step idempotent and replayable on load. Do not claim cross-key atomicity from `UpdateAsync`.
- A timeout, disconnect or HTTP error is an **unknown outcome**: the write may or may not have committed. Never blindly re-send a non-idempotent operation. Record an operation or transaction ID under the key, then retry idempotently or reconcile by re-reading with caching bypassed (`GetAsync` with `DataStoreGetOptions.UseCache = false`) or inside the next `UpdateAsync` callback.
- Retry transient failures with capped exponential backoff plus jitter. Queue operations per key, never in parallel. After an unknown outcome, do not overwrite with an older in-memory snapshot via `SetAsync`, which can discard a newer committed write. A newer `Version` in key info shows the read saw another stored version, not which business operation produced it.
- Claim durability only after the platform reports success and you record the resulting version/evidence, or a fresh read confirms it.

### Session locking, ownership and stale writers

When two servers can edit the same player record (teleport, quick rejoin, retry after a partition), use a lease plus fencing:

- Acquire the lock inside `UpdateAsync`: read the stored owner id, lease expiry and monotonic epoch/fencing token. Write only if the record is unlocked, the lease expired, or the lock is yours. Increment the epoch on every new acquisition.
- **Check ownership on every write**, not only at session start. Inside each save's `UpdateAsync` callback verify the stored owner id equals yours, the epoch matches the one you acquired, and the lease is still valid. If not, return `nil` and abandon the write; reload or leave the session. This stops a stale writer paused past lease expiry from overwriting the new owner's state.
- Refresh the lease with margin, accounting for clock skew and slow requests; do not rely on a local clock alone for safety. Release only if the stored owner and epoch are still yours; never remove another owner's newer lock.
- If the lock belongs to another live server, do not force-unlock: wait, retry, or use a safe fallback. Test lease expiry and a paused stale writer resuming after a new owner acquired the record.

## Purchases and receipts

`ProcessReceipt` must make the grant durable, idempotent and deduplicated by the receipt's `PurchaseId`. A handler may be invoked again after an error, and retries can occur on another server, so it can race with itself.

1. **Keep the receipt ID and granted state in one key when possible.** In the `UpdateAsync` callback, if `PurchaseId` is already recorded as granted, return the record unchanged. Otherwise add the grant and the receipt ID together and commit. The per-key atomic transform makes check-and-grant race-safe across servers.
2. **Return `PurchaseGranted` only after that durable commit is confirmed.** If the write failed or its outcome is unknown, return `NotProcessedYet`; the receipt may be retried. On retry, reconcile from the stored record: if the receipt ID is present, grant nothing again and return `PurchaseGranted`; otherwise perform the single commit.
3. **Do not apply an irreversible grant to the session before commit.** Apply idempotently after confirmation, or keep a provisional grant that is harmless to replay and reconcile it from the durable record. Replaying a receipt must never add a second item.
4. **Two servers processing the same receipt concurrently:** both callbacks may run. The transform that observes no receipt commits grant + receipt ID once; the other reruns against that committed value, sees the receipt ID, grants nothing and confirms. A session lock or in-memory "processing" flag cannot coordinate servers.
5. **Grant and receipt in separate keys are not atomic.** Use a recoverable cross-key transaction: a transaction record with states (pending, applied), idempotent per-item application keys and recovery on the next receipt call or player load. A crash between writes must converge to exactly one grant, never a missing or double grant.
6. Keep one receipt handler for the experience. Validate that the purchase maps to a real product before granting; log the `PurchaseId` and outcome.

## Trading, testing and cleanup

- Trades span two player keys, so no single `UpdateAsync` is atomic. Validate both sides; persist a transaction record with participants, items, id and state; reserve or escrow items so neither side can spend them twice; make apply and rollback idempotent and replayable on load or reconnect. Recover pending transactions on rejoin, check ownership/lease on each participant's later writes, and delete the record only after both sides are durable.
- Never trust client trade payloads. Log money and item movements with player, item, amount, reason and transaction id.
- Use a separate test environment or key prefix and verify it before any save-mutating test. Test new/existing player, corrupted load, load failure, retries, rejoin persistence, duplicate and concurrent `ProcessReceipt` on two servers, write error before commit, commit whose response was lost, lock contention, lease expiry with a paused stale writer, and shutdown flush. Back up real data; never migrate live data without the owner's approval.

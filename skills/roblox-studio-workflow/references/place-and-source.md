# Place, source and test environment checklist

## What to discover before editing

| Question | Where to look |
|---|---|
| Is there a Rojo project? | `default.project.json`, `*.project.json`, project docs |
| Where do scripts live? | Source tree, project mapping, Studio hierarchy |
| Is a place file part of the repo? | `*.rbxl`, `*.rbxlx`, project docs |
| Which place is intended for tests? | Project docs, local config, test instructions |
| Is Studio open, and in which mode? | Studio title, Play button state, available bridge query |
| Is sync active? | Running processes or sync status, live instance versus files |
| Are there local test flags? | Source config, environment flags, test harness |

If you cannot answer which place is open, do not perform place-level saves or destructive edits.

## File versus DataModel mismatch

Symptoms: a script exists in files but not in Studio, an old version runs in Play, or a manual Studio edit disappears after sync.

1. Confirm the file path maps to the Studio path in the project mapping.
2. Compare script content in files and Studio directly (path, source length, checksum or text).
3. If files win, re-sync and re-check; then restart Play if the changed script is loaded once at startup.
4. If Studio has extra manual edits, decide whether to port them to files or discard them with the owner's agreement.
5. Record the resolution: which side was authoritative and what was changed.

## Test place hygiene

- Use a dedicated private test place or local file. Do not test save-mutating logic in a live shared place.
- Back up the place before geometry, DataStore migration or broad asset changes.
- Keep test credentials, user IDs and save keys out of the repository and out of reports.
- Before any save-mutating test, confirm the DataStore environment (live versus test) and the key prefix.
- Remove test injections, debug remotes, cheats and overlays after tests.

## Publish and sharing gates

Ask for explicit owner approval before any of the following:

- Saving a place that others use or have open.
- Publishing or updating a public experience.
- Changing permissions, collaborators, groups or API access.
- Installing plugins or running third-party executables.
- Pushing to a public remote, creating a public repository or distributing assets.

Local staging, local commits and local archives are not publication; keep them distinct in status reports.

## Minimal report fields

- Change: files and instances touched.
- Environment: place name/type, mode, sync state.
- Verification: what was checked, result label and evidence.
- Not done: publication, push, live-place save, plugin install (when applicable).
- Residual risk: what remains untested and why.

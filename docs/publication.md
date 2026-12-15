# Publication metadata and checklist

## Repository metadata

- **Proposed repository:** `mortvyyded/roblox-agent-skills`
- **Short description:** `Agent-agnostic Roblox Skills for Studio workflow, Luau, DataStore, UI/input, performance, audio, animation, VFX, NPC AI and verification.`
- **Topics:** `roblox`, `roblox-studio`, `luau`, `agent-skills`, `ai-agents`, `coding-agents`, `game-development`, `gamedev`, `datastore`, `game-audio`

## Publication checklist

1. Obtain owner approval for public distribution and confirm the GPL-3.0-only licensing plan.
2. Create the GitHub repository `mortvyyded/roblox-agent-skills` (empty, no generated files).
3. Set the repository description and topics above.
4. Push the clean `main` branch without release archives or private project files.
5. Confirm GitHub Actions runs on the push and both `tools/validate_rc.py` and `tools/test_validator.py` pass with Python 3.12.
6. Tag the release `v1.0.0-rc.3` and create a GitHub Release marked **Pre-release**, using `RELEASE_NOTES.md` as the body.
7. Attach `roblox-agent-skills-1.0.0-rc.3.zip` and its `.sha256` file as release assets; verify the published checksum matches the ZIP.
8. Verify the downloaded ZIP contains the same file tree recorded in `manifest.json`, and that individual skills still work when installed alone.
9. Keep archives out of Git history; publish future changes through reviewed pull requests and CI.

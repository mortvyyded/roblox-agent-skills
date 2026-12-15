---
name: roblox-audio
description: "Use when adding, fixing or reviewing Roblox audio: playback, Sound and modern audio objects, spatial sound, music and adaptive layers, buses and ducking, loudness, variation, timing and measuring what players actually hear. Not for visual effects or UI layout."
license: GPL-3.0-only
---

# Roblox audio

Game audio has two layers: what you authored in assets and code, and what reaches the player's ears. Verify both. A sound playing in Studio with no error is not proof that it is audible, balanced or timed correctly.

## When to use

- Adding SFX, music, ambience or voice playback.
- A sound is missing, too quiet, too loud, positional when it should be 2D, or late relative to the action.
- Building adaptive music, ducking, buses or audio settings.
- You need to measure output rather than judge by source settings.

## Playback models

Roblox has two documented models. Choose one per feature and avoid mixing them accidentally.

**Legacy Sound objects** (`Sound`, `SoundGroup`, `SoundEffect`) remain common:

- Parent a 3D `Sound` to a `BasePart` (volumetric, position follows the part) or an `Attachment` (point source). Parented to `Workspace` or `SoundService` it behaves as non-positional (2D/global).
- Set `RollOffMode`, `RollOffMinDistance` and `RollOffMaxDistance` deliberately. The default maximum roll-off distance is very large (10000), which makes many sounds audible everywhere; set a realistic max. `InverseTapered` is a common natural falloff choice.
- `SoundGroup` routes a set of sounds for shared volume and effects. `SoundEffect` instances (for example `CompressorSoundEffect`) apply to their group; use a side-chain compressor on the music group keyed from the SFX group for ducking.
- `Sound.Volume` has a documented range of 0–10; values above 1 are not automatically clamped to 1. A gain above unity increases the source level and can push the summed mix into clipping; balance levels, loudness and headroom deliberately. Clipping is a property of the resulting mix, not of one `Sound.Volume` setting. `PlaybackSpeed` and `TimePosition` are not replicated; set them on the client that should hear the change.
- For rapid one-shots, check `IsPlaying` or use a small pool of positioned sounds; creating a new Sound per shot can cost more than reusing one.

**Modern audio objects** (`AudioPlayer`, `AudioEmitter`, `AudioListener`, `AudioDeviceOutput`, `AudioDeviceInput`, `Wire`):

- `AudioPlayer` loads and plays an asset, with `Volume`, `PlaybackSpeed`, `Looping` and `TimePosition`.
- A 2D sound graph is `AudioPlayer` → `Wire` → `AudioDeviceOutput`. A 3D graph wires `AudioPlayer` → `AudioEmitter` at the source and `AudioListener` → `AudioDeviceOutput`; the emitter and listener must sit in a positioned parent (`Attachment`, `Camera` or `PVInstance`). `SoundService.DefaultListenerLocation` accepts `Default`, `None`, `Character` or `Camera` for the default `AudioListener`; legacy `Sound` spatialization instead follows the legacy listener settings (`SoundService.ListenerType`, `ListenerObject`, `ListenerCFrame`). Check which model is in use before changing listener settings.
- `AudioEmitter` carries a distance attenuation curve (`SetDistanceAttenuation`, `DistanceAttenuationMode` and bounds). Configure it rather than relying on defaults. Check the current Creator Documentation for exact property names and wiring before writing code.
- Verify the graph in Play; a missing Wire or an emitter not parented into the world produces silence or non-spatial sound.

## Timing and authority

- Play player-feedback sounds on the client that performed the action, not after a server round trip, unless the sound must confirm a server-authorized outcome. Confirmations (reward, purchase) belong where the outcome is certain.
- Animate timing against the actual event, not a fixed delay, when possible. For music-synced SFX, compute from playback position or a shared clock.
- On the server, avoid playing per-player local SFX; replicate state and let clients play sound.

## Mix and loudness

- Define buses or groups (Music, SFX, Ambience, UI, Voice) with base levels. Apply user volume settings as multipliers; do not rewrite base gains for every setting change.
- Slider-to-gain: human loudness perception is roughly logarithmic. Mapping a 0..1 slider through a curve (for example squared or another perceptual taper) is a design choice, not a universal rule; choose the taper by listening and measurement, and keep a mute floor at 0.
- Clipping: check the sum of overlapping sounds at the output. Many full-volume SFX at once can exceed 0 dBFS and distort even when each source is within its own `Volume` range. Leave headroom and duck music under important SFX.
- Ducking: reduce music/ambience gain while critical VO or rewards play, with a smooth attack and release. A side-chain compressor on a group or a small gain tween both work; choose one owner for the gain to avoid fighting.
- Variation: pitch-shift and rotate a few variants for frequent sounds so mechanical actions do not fatigue. Keep critical feedback recognizable.
- Preload sounds that must start instantly (`ContentProvider:PreloadAsync` or the modern asset loading path). Lazy loading causes first-play delay or silence.

## Measuring what players hear

Numbers beat adjectives for balance and timing. Where the environment supports it, capture actual output (loopback or in-experience probes) and measure:

- peak and RMS/level envelope, integrated loudness (LUFS) for long beds, clipping events;
- rise time (10→90% of level) for impact cues;
- latency between the action event and the audible onset;
- gain change when a menu opens, a broadcast starts or a zone changes.

Compare against the intended mix, on the target device/output. Headphones versus speakers changes perceived bass and loudness. If you cannot capture audio, say the mix is unverified rather than "balanced".

## Checklist

- [ ] Correct 2D/3D parent and roll-off; audible at the intended distances.
- [ ] Preloaded where instant feedback matters.
- [ ] Source played where the event is authoritative.
- [ ] Volume curve (optional design choice) chosen deliberately; no clipping at full load.
- [ ] Buses/ducking have one owner; settings persist per player.
- [ ] One-shot cleanup; no leaked looping sounds after death/respawn/menu.
- [ ] Measured output or explicitly marked unverified.
- [ ] Spatialization and loudness checked with headphones and speakers if possible.

## Provenance note

This skill is a **mixed** work: audio/mix guidance adapted from GPL-3.0 ZeroScript, Roblox Sound/audio-object specifics from MIT `roblox-brain` `roblox-audio`, and general audio design from Apache-2.0 `awesome-gamedev-agent-skills`. API claims were checked against Roblox Creator Documentation. See `LICENSES/` and `NOTICE.md`. It is not a clean-room rewrite.

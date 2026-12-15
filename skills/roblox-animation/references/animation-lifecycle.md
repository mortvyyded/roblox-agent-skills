# Animation state and teardown checklist

## Common bugs and first checks

| Symptom | Check first |
|---|---|
| Pose sticks after action | Is the track stopped/faded on state change? Is a procedural offset still applied? |
| Swing looks right but hit feels late | Is damage fired on the animation marker/frame, or after a fixed wait? Is server latency added? |
| Robotic snap between states | Fade time and priority: two tracks fighting, or zero fade |
| First use shows default pose | Asset not preloaded; load failure not handled |
| Character floats or arms distort | Root motion applied twice; IK chain or target wrong |
| Effect loops after death | Connections not disconnected on respawn/removal; track stopped without cleanup |

## Teardown sequence for a character or NPC

1. Mark the entity as no longer active so actions are rejected.
2. Stop the current state's tracks and fade out looping layers.
3. Clear procedural offsets and disable IK.
4. Disconnect state/marker connections owned by the entity.
5. Release pooled resources and references.
6. On respawn, rebuild state from scratch rather than assuming the previous rig.

## Multiple owners

If a base locomotion controller and an action controller both animate the rig:

- Give locomotion a lower-priority looping layer and actions a higher-priority layer.
- Action layer fades in, plays, and fades out to restore locomotion.
- On action interrupt, fade the old action out and the new one in; do not let the old one keep running at low weight.
- Any procedural layer (aim, recoil) has a single writer and an explicit additive formula. Remove its contribution when the state ends.

## Testing

- Trigger every action twice in a row and interrupt each one with another.
- Die during wind-up, during the active window and during recovery; respawn and check the rig.
- Test with latency emulation if available; gameplay hit timing should still match the visible action closely enough for players.
- Watch for console warnings about missing animations or invalid rigs.

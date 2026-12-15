---
name: roblox-ui-input
description: "Use when building, fixing or auditing Roblox UI and input: HUDs, menus, responsive layouts on phone, gamepad and desktop, focus, touch, mouse and keyboard routing, safe areas, accessibility, reduced motion, contrast and readable text. Not for game feel or VFX."
license: GPL-3.0-only
---

# Roblox UI and input

Roblox UI must work on phone, tablet, desktop and console, with touch, mouse/keyboard and gamepad. A layout that fits one screen is not finished. Build structure first, then scale, then input, then accessibility.

## When to use

- Building or changing HUDs, menus, dialogs, touch controls or gamepad navigation.
- A UI overlaps, clips, goes off-screen or becomes unreadable on a device.
- Buttons cannot be reached by gamepad focus or fight with movement input.
- You need to audit contrast, text scaling, motion or screen-reader friendliness.

## Structure and layout

- Use Containers to arrange siblings: `UIListLayout`, `UIGridLayout`, `UIPadding`, `UIStroke`, `UIScale`. Use scale-based sizes and `UIAspectRatioConstraint` for shapes; use `UISizeConstraint` for minimum touch targets.
- Design at a reference size (for example 1280×720 or a phone portrait size) and verify at narrow, wide and tall aspect ratios. Anchors and containers should absorb the difference, not absolute pixel guesses.
- For full-screen layouts use `ScreenGui.IgnoreGuiInset` deliberately and account for device safe areas. Never place critical controls under notches or system bars.
- Text must wrap or resize predictably. Use `TextWrapped`, `AutomaticSize` and a readable minimum size; avoid fixed boxes that truncate important labels.
- Keep one visual language: shared padding, corner radius, stroke and color tokens. Do not set style properties ad hoc per button.

## Input routing

- Define actions (dash, interact, confirm, back, open menu) separately from physical keys. Roblox's Input Action System (`InputAction`, `InputBinding`) is the modern way to declare context-specific actions and bindings; older code may use `UserInputService` and `ContextActionService`, which are still common.
- `UserInputService.PreferredInput` is the likely primary input family (Touch, Gamepad, KeyboardAndMouse, MicroGamepad) based on the device and recent interaction. It is not simply the last input type; use `GetLastInputType()` when you need the most recent one. Use `PreferredInput` (and its change signal) to swap prompts and control hints; do not use `TouchEnabled` as mobile detection.
- Context matters: when a menu or text field has focus, gameplay keys must not fire. Disable movement/action processing while a modal is open, not just visually cover it.
- Gamepad: make every interactive control reachable with focus. Set an explicit `Selectable`/`SelectionOrder`, select a sensible default when a menu opens, and restore focus when it closes. Support Back/Cancel consistently.
- Touch: make targets comfortable to hit on the smallest supported phone. Verify spacing, edge reach and overlapping hit regions rather than trusting a single pixel value; avoid tiny close buttons.
- Mouse: hover and click states must be visible and not required for operation.

## Accessibility

- `GuiService.ReducedMotionEnabled` (read-only) tells you whether the player asked for less motion. When true, skip camera or UI motion tweens or replace them with a non-moving transition (for example an immediate change or short fade; do not assume every tween must use `Time = 0`). Do not over-animate menus by default.
- `GuiService.PreferredTransparency` returns the player's preferred background transparency (0–1): 1 means the default background transparency and 0 means fully opaque. The documented approach is to multiply a background's `BackgroundTransparency` by it; apply it to backgrounds and panels, not as a general fade multiplier for foreground elements, and keep critical text readable.
- `GuiService.PreferredTextSize` is the player's preferred text size as an `Enum.PreferredTextSize` value (Medium default). `TextScaled` does not automatically scale with it; `AutomaticSize` lets bounds grow and `TextWrapped` wraps. Note that `UITextSizeConstraint` min/max bounds still clamp text regardless of the setting, so choose bounds that accommodate larger preferences instead of hard-coded clipping.
- Contrast: body text should have clear contrast against its background (a common target is at least 4.5:1 for normal text). Do not rely on color alone to convey state; pair with icon, shape or label.
- Provide volume and effects toggles; do not encode critical feedback only in sound.
- Keyboard-only operation should reach every menu action.

## Feedback and state

- Every button gives immediate visual feedback (pressed, disabled, loading, success, failure). Prevent double-submit while an action is pending.
- Use `Activated` for click/tap activation where appropriate. Mouse-only signals (`MouseButton1Down`) miss touch and gamepad.
- Update HUD values by event or change, not by polling every frame in a heavy loop.
- Keep text localization-friendly: no baked text in images, no concatenation that assumes word order.

## Testing checklist

- [ ] Layout at narrow phone portrait, wide desktop and console-safe aspect.
- [ ] All buttons inside the viewport with no unintended overlap; critical controls clear of safe areas.
- [ ] Menu focus works with gamepad; gameplay keys blocked while modal is open.
- [ ] Touch targets large enough; hover not required.
- [ ] Readable text after `PreferredTextSize` change; contrast checked.
- [ ] Reduced motion honored; backgrounds respond to transparency preference.
- [ ] Console clean after open/close/back/escape cycles.
- [ ] Double-click and disabled states behave.

## Provenance note

This skill is a **mixed** work: general UI craft and accessibility direction adapted from GPL-3.0 ZeroScript skills, Roblox GUI/input specifics from MIT `roblox-brain`, and cross-platform UI/input principles from Apache-2.0 `awesome-gamedev-agent-skills`. Official API behavior was checked against Roblox Creator Documentation. See `LICENSES/` and `NOTICE.md`. It is not a clean-room rewrite.

---
name: mom-toucan
description: Explain, troubleshoot, or customize Mom’s 42-key beekeeb Toucan2 with ZMK. Use for her mom-toucan layout, Excel shortcuts, ZMK Studio remaps, new keyboard behaviors, and firmware for the two halves.
---

# Mom’s Toucan2

Use the [mom-toucan branch](https://github.com/KapJ1coH/zmk-keyboard-toucan2/tree/mom-toucan) as the upstream reference. Prefer the user's current checkout or fork when present. Read [the current keymap](https://github.com/KapJ1coH/zmk-keyboard-toucan2/blob/mom-toucan/config/toucan.keymap) for exact bindings and [the illustrated README](https://github.com/KapJ1coH/zmk-keyboard-toucan2/blob/mom-toucan/README.md#keyboard-map) for physical positions and setup steps. Use repository-relative paths below from the Mom Toucan checkout. For a chat without workspace access, use the linked sources if available and treat the defaults below as a starting point. The installed firmware and any saved Studio remaps determine what the keyboard actually does.

## Explain the keyboard

Give the physical key, which keys to keep held, and the order to press and release them. Use the letter or symbol from the ABC map to identify a position on another layer. Ask which app or OS she uses only when it changes the shortcut. Windows desktop Excel is her main spreadsheet app and she also uses a MacBook.

These are the default controls when this skill was written.

- **ABC** is QWERTY. On Windows, hold the far-left Ctrl on the middle row, tap the A next to it, and release Ctrl. On a Mac, hold the outer left Win/⌘ thumb key and tap A. Ctrl and Shift on ABC are ordinary hold modifiers.
- **NUM** is the middle right thumb. Tap to lock the numpad, tap again to return to ABC, or hold NUM while entering a number. From NUM, **J K L** type **4 5 6** and the **/** position sends the decimal point.
- **NAV** is the middle left thumb. Hold it to use **I J K L** for up, left, down and right. It temporarily takes priority over locked NUM. In NAV, hold the **A** position for Ctrl, **S** for Shift, **D** for Win/⌘, or **G** for Ctrl+Shift while pressing an arrow. The ABC A key is a modifier in NAV.
- **SYM** is reached by holding NAV first, then the outer right Alt thumb. For **SYS**, hold NAV first, then the middle right NUM thumb. In SYS, **A** selects Bluetooth profile 1, **S** selects profile 2, and **Z** unlocks Studio. **Backspace** in SYS clears the selected pairing.
- **MOU** appears while touching the trackpad. The thumb keys become mouse buttons. Lift the finger from the trackpad before trying a thumb shortcut.

## Choose how to make a change

Use **ZMK Studio** for a straightforward on-device remap with an existing behavior. Connect the left half over USB, open [ZMK Studio](https://zmk.studio/), unlock through SYS + Z, and guide her to the exact layer and physical position. Save and test the remap in the app she names. If a newly flashed source change is missing, check for saved Studio settings. **Restore Stock Settings** clears those remaps, so record the edits she wants to keep before using it. See the [Studio guide for ZMK v0.3](https://v0-3-branch.zmk.dev/docs/features/studio).

Use **firmware source** for a shareable layout or new behavior, such as a combo, a custom tap-and-hold action, a new layer, or a trackpad change. Start with the requested action, its physical location and how she will activate and exit it. Distinguish **hold while active**, **tap for the next key**, and **tap to stay on until switched off**. For example, if she wants tap-Ctrl then A, consider a sticky Ctrl on a reachable slot and make sure A still sends the letter in that layer or after leaving it. For a locked NAV or SYM, check the exit key and what happens when NUM is already on.

## Edit and verify firmware

1. Work in the current Mom checkout or her fork. Use `config/toucan.keymap` for bindings and keep the shield keymap pointing to it. Each active layer has 42 bindings in physical order, with three 12-key rows and a final row of six thumbs. `&trans` falls through to a lower active layer, while `&none` blocks the position. Check layer ordering, touch activation, and how the new binding affects typing and pairing. Keep an accessible route to ABC and Studio unlock.
2. Match behaviors to the ZMK revision in `config/west.yml`. Trackpad gestures are defined in `boards/shields/toucan/toucan.dtsi` and `toucan_right.overlay` in the same directory, with layer-specific overrides in the keymap. Verify Excel shortcuts for the requested OS before assigning them. [ZMK behavior reference](https://v0-3-branch.zmk.dev/docs/keymaps/behaviors) · [Microsoft Excel shortcuts](https://support.microsoft.com/en-gb/accessibility/excel/keyboard-shortcuts-in-excel)
3. When a change alters a map, run `python3 maps/generate.py` from the checkout with Python 3.10 or newer and update the relevant README instructions and image descriptions. Extend the generator's labels if the new behavior needs one. Keep the maps visible directly in the README.
4. Build both halves with `nu build.nu` on a machine with the repository's Nushell and Docker setup, or use `nu build.nu --offline` after the first successful setup. Check that the build used the current keymap and produced fresh `.build/firmware/toucan2-mom-left.uf2` and `.build/firmware/toucan2-mom-right.uf2`. For GitHub Actions, check that the workflow is enabled and identify the run for the exact commit. If publishing an updated firmware bundle is requested, publish both files from that verified build together.
5. Report the changed keys using their physical positions and offer a short test in her app, with an escape or rollback action for new modes. Distinguish changes verified in the source, successful firmware builds, and behavior tested on the physical keyboard. If flashing is requested, use the README's per-half procedure and keep the last working pair of UF2 files available for rollback.

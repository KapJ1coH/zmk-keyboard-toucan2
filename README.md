# Tim’s Toucan2

[Keyboard map](#keyboard-map) · [Setup and pairing](#setup-and-pairing) · [Customize](#customize) · [Build and flash](#build-and-flash)

## Keyboard map

[Base](#base) · [Shift](#shift) · [EXT](#ext) · [Sym](#sym) · [Sym.2](#sym2) · [FNC](#fnc) · [Mouse](#mouse)

The diagrams show the 42-key Toucan2 with Tim’s Urchin layout. Orange marks the extra Toucan keys. On a home-row mod key, the top label is the tap and the bottom label is the hold. **↳** passes through to the layer underneath and **—** marks an unused key.

For printing, download [the standalone keyboard map](keyboard-map.html) and open it in a browser.

### Base

![Base layer, including the Urchin letter positions, home-row modifiers and six thumb keys](maps/base.svg)

Tap the middle-left thumb for **EXT**, the middle-right thumb for **Sym**, or the inner-right thumb for **Shift**. Tap **A + H** together for Caps Word.

### Shift

![Shift layer, showing uppercase letters and shifted punctuation](maps/shift.svg)

Tap the inner-right thumb to shift the next key, or hold it to type several shifted keys in a row.

### EXT

![EXT layer, with editing shortcuts and sticky modifiers on the left and arrow keys on the right](maps/ext.svg)

Use the middle-left thumb for navigation and editing. Tap a modifier on the left to apply it to the next key. The Backspace/Delete key sends Delete with Shift held.

### Sym

![Sym layer, with punctuation on the left and a numpad on the right](maps/sym.svg)

Use the middle-right thumb for numbers and symbols. The right-hand digits follow a numpad arrangement.

### Sym.2

![Sym.2 layer, showing additional symbols and shifted digits](maps/sym2.svg)

Hold **Space + Sym** together, or tap the Space position while on Sym.

### FNC

![Function layer, showing F1 through F12, Bluetooth profiles, Studio unlock and the bootloader key](maps/fnc.svg)

Hold **EXT**, then hold **Sym**. You can also hold **Sym**, then hold **EXT**. This layer contains function keys, Bluetooth controls and Studio unlock.

### Mouse

![Mouse layer, showing left, right and middle clicks on the six thumb keys](maps/mouse.svg)

Touch the trackpad to use the thumb keys as mouse buttons. EXT and Sym turn one-finger pointer movement into scrolling.

## Setup and pairing

1. Power both halves and connect the **left** half with a USB data cable. Test both halves in a text editor.
2. To pair over Bluetooth, unplug USB and open **FNC**. Tap **X** for BT 1 and select **Toucan** in your computer’s Bluetooth settings. **J**, **K**, **comma** and the outer-left **Shift** select profiles 2 through 5.
3. To replace a pairing, forget the keyboard on the computer and select the matching profile on the keyboard. On FNC, tap **G** to clear that profile, then pair again.

## Customize

- **Keymap.** Edit [`config/toucan.keymap`](config/toucan.keymap) on **tim-toucan**. Each layer has three rows of 12 positions and one row of six thumbs. For example, change `&kp ESC` to `&kp DEL` in the first position of the second row of `default_layer` to turn Escape into forward Delete. Update the diagrams if you change the layout. [ZMK keycodes](https://v0-3-branch.zmk.dev/docs/keymaps/list-of-keycodes)
- **ZMK Studio.** Connect the left half over USB and open [ZMK Studio](https://zmk.studio/) in Chrome or Edge. In FNC, tap the **period** position to unlock editing. Select a key, choose its action, and save. Use **Restore Stock Settings** to discard saved Studio remaps and return to the firmware keymap. [ZMK Studio guide](https://v0-3-branch.zmk.dev/docs/features/studio)
- **Hardware settings.** Edit the [left configuration](boards/shields/toucan/toucan_left.conf) or [right configuration](boards/shields/toucan/toucan_right.conf) for per-half settings. The [right overlay](boards/shields/toucan/toucan_right.overlay) controls trackpad sensitivity and scroll direction. Swipe shortcuts are in [`toucan.dtsi`](boards/shields/toucan/toucan.dtsi).

## Build and flash

On Linux, install [Nushell](https://www.nushell.sh/book/installation.html) and start [Docker](https://docs.docker.com/engine/install/). Run this from your checkout of **tim-toucan**.

```nu
nu build.nu
```

The first build downloads the dependencies and Docker image. After that, use `nu build.nu --offline`. Both UF2 files are written to `.build/firmware/`.

Connect the left half with a USB data cable, double-tap its reset button, and copy `toucan2-tim-left.uf2` to the drive that appears. Repeat with `toucan2-tim-right.uf2` on the right half. Test both halves over USB through the left half before using Bluetooth. [ZMK flashing guide](https://v0-3-branch.zmk.dev/docs/user-setup#flashing-uf2-files)

## License

The code in this repo is available under the MIT license.

The included shield nice_view_gem is modified from https://github.com/M165437/nice-view-gem licensed under the MIT License.

The linked trackpad module is based on https://github.com/geeksville/zmk_driver_azoteq

ZMK code snippets are taken from the ZMK documentation under the MIT license.

The embedded font QuinqueFive is designed by GGBotNet, licensed under the SIL Open Font License, Version 1.1.

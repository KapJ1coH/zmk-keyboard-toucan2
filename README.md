# Mom’s Toucan2

[Keyboard map](#keyboard-map) · [First-time setup](#first-time-setup) · [Change a key](#change-a-key) · [Build and install firmware](#build-and-install-firmware)

## Keyboard map

The map shows the 42 keys as you see them while typing. The gap separates the left and right halves. The short bottom row contains the six thumb keys.

### BASE · Everyday typing

```text
Tab     Q       W       E       R       T       │ Y       U       I       O       P       Bksp
Ctrl    A       S       D       F       G       │ H       J       K       L       ;       '
Shift   Z       X       C       V       B       │ N       M       ,       .       /       Esc
                        Win/⌘   NAV     Space   │ Enter   SYM     R Alt
```

Hold **NAV** with your left thumb for numbers and arrows. Hold **SYM** with your right thumb for symbols. Hold **both** for function keys and volume. Release the thumb keys to return to normal typing.

### NAV · Numbers, arrows and Bluetooth

```text
Tab     1       2       3       4       5       │ 6       7       8       9       0       Bksp
BT clr  BT 1    BT 2    BT 3    BT 4    BT 5    │ ←       ↓       ↑       →       ·       ·
Shift   Unlock  ·       ·       ·       ·       │ ·       ·       ·       ·       ·       ·
                        Win/⌘   ·       Space   │ Enter   ·       R Alt
```

**BT 1–5** select a Bluetooth profile. **BT clr** clears the pairing for the selected profile. **Unlock** lets ZMK Studio edit the keyboard. The **·** symbol means the key uses the next active layer underneath it.

### SYM · Symbols

```text
Tab     !       @       #       $       %       │ ^       &       Num *   (       )       Bksp
Ctrl    ·       ·       ·       ·       ·       │ -       =       [       ]       \       `
Shift   ·       ·       ·       ·       ·       │ _       +       {       }       |       ~
                        Win/⌘   ·       Space   │ Enter   ·       R Alt
```

**Num *** sends keypad multiply. Your computer’s keyboard language determines which characters appear. The punctuation shown here assumes a US QWERTY layout.

### ADJ · Function keys and volume

```text
—       ·       F7      F8      F9      F12     │ Vol−    Mute    Vol+    ·       ·       Bksp
Ctrl    ·       F4      F5      F6      F11     │ ·       ·       ·       ·       ·       ·
—       ·       F1      F2      F3      F10     │ ·       ·       ·       ·       ·       ·
                        Win/⌘   NAV     Space   │ Enter   SYM     R Alt
```

**—** marks two existing bindings that don’t send a usable action. The far-left top and bottom keys are assigned `&mo TAB` and `&bt LSHFT` on this layer.

### MOU · Trackpad clicks

Touch the trackpad to activate this layer. The letter rows pass through to the layers underneath and the thumbs become mouse buttons while you touch the pad.

```text
·       ·       ·       ·       ·       ·       │ ·       ·       ·       ·       ·       ·
·       ·       ·       ·       ·       ·       │ ·       ·       ·       ·       ·       ·
·       ·       ·       ·       ·       ·       │ ·       ·       ·       ·       ·       ·
                        Middle  Left    Right   │ Left    Right   Middle
```

Slide one finger to move the pointer. Slide two fingers to scroll. Holding NAV or SYM also turns pointer movement into scrolling.

## First-time setup

1. Power on both halves. For a wired test, connect the **left** half to the computer with a USB data cable. Open a text editor and try typing with both halves. The right half sends its keys through the left half.
2. To use Bluetooth, unplug the USB cable and keep both halves powered. Hold **NAV** and press **A** to select the first Bluetooth profile. Open Bluetooth settings on the computer and pair with **Toucan**. Use **NAV + S**, **D**, **F** or **G** for profiles 2 through 5 on other devices.
3. If the keyboard was already paired to a device and will no longer reconnect, forget **Toucan** on that device. Select the matching profile on the keyboard, then hold **NAV** and press the far-left **Ctrl** key to clear that profile. Pair again.

## Change a key

### On the keyboard with ZMK Studio

Use this for quick changes such as turning **Caps Lock** on at a key position or swapping two keys.

1. Connect the left half with a USB data cable. Open [ZMK Studio](https://zmk.studio/) in Chrome or Edge, choose **Connect**, then select the Toucan’s USB serial device.
2. Hold **NAV**, tap **Z**, then release **NAV**. This unlocks editing.
3. Choose **BASE** or another layer, click the key you want to change, and choose its new action. Save the changes and test them in a text editor. Keep the **NAV** and **Unlock** bindings handy so you can get back into Studio.
4. Studio saves changes on the keyboard. To go back to the layout in the installed firmware, use **Restore Stock Settings** in Studio. This discards your saved Studio remaps. [ZMK Studio guide](https://v0-3-branch.zmk.dev/docs/features/studio)

### In GitHub for changes you want to keep in the source

1. Sign in to GitHub and open [`config/toucan.keymap`](config/toucan.keymap) on the **mom-toucan** branch. If you only have read access, use **Fork → Create a new fork**, clear **Copy the `main` branch only**, then switch to **mom-toucan** in your fork.
2. Click the pencil icon. Find the layer you want, such as `base`. Each of its first three binding rows has six keys for the left half and six for the right. The last row has three thumb keys per half.
3. Replace one binding in place. For example, change the last `&kp ESC` in the third BASE row to `&kp DEL` to make that key forward Delete. Keep the number and order of positions. `&kp` sends a key, `&mo 1` holds the NAV layer, and `&trans` passes a press to the next active layer. [ZMK keycode list](https://v0-3-branch.zmk.dev/docs/keymaps/list-of-keycodes)
4. Click **Commit changes…**, describe your change and commit directly to **mom-toucan**. Then follow the build and flash steps below. Update the map above if you want it to reflect your new layout.

If you previously remapped keys in Studio, its saved changes can override a newly flashed layout. Use **Restore Stock Settings** in Studio after flashing if you want to load the keymap from the new firmware.

## Build and install firmware

### Download a GitHub build

1. Open **Actions** in the repository you edited, select **Build ZMK firmware** and open the run for your commit on **mom-toucan**. GitHub builds after each push. If the Actions tab asks to enable workflows, a repository owner can click **Enable workflows**. If there’s no run for your commit, use **Run workflow**, select **mom-toucan**, and start the build.
2. Wait for a green check. While signed in, download **firmware** from the run’s **Artifacts** section and unzip it. Keep a copy of a working build so you can go back to it later. [GitHub artifact guide](https://docs.github.com/en/actions/how-tos/manage-workflow-runs/download-workflow-artifacts)

### Build locally with Nushell and Docker

Install [Nushell](https://www.nushell.sh/book/installation.html) and [Docker Engine](https://docs.docker.com/engine/install/) on Linux. With Docker running and accessible to your account, run this from your checkout of the **mom-toucan** branch.

```nu
nu build.nu
```

The first run downloads the ZMK build image and dependencies. The script reads your current local keymap and writes `.build/firmware/toucan2-mom-left.uf2` and `.build/firmware/toucan2-mom-right.uf2`. After a successful setup, use `nu build.nu --offline` to rebuild with the cached image and dependencies.

### Flash the two halves

1. Connect the **left** half with a USB data cable and quickly press its reset button twice. A removable drive should appear.
2. Copy the **left** `.uf2` file onto that drive. In the GitHub download, look for the file starting with `toucan_left`. The drive should disappear as the controller restarts.
3. Connect the **right** half and repeat with the **right** file, which starts with `toucan_right` in the GitHub download.
4. With both halves powered, test letters, space, arrows and the trackpad over USB through the left half first. Then test Bluetooth.

Leave the `settings_reset` file in the ZIP for troubleshooting. It erases stored settings, including Bluetooth pairings. If the halves stop talking to each other after flashing, first check that both are powered and that each received its own file. [ZMK flashing guide](https://v0-3-branch.zmk.dev/docs/user-setup#flashing-uf2-files) · [Split pairing troubleshooting](https://v0-3-branch.zmk.dev/docs/troubleshooting/connection-issues)

## Other settings

- Per-half settings such as sleep time and display style live in [`toucan_left.conf`](boards/shields/toucan/toucan_left.conf) and [`toucan_right.conf`](boards/shields/toucan/toucan_right.conf).
- To change trackpad sensitivity or scroll direction, look for `tps43_trackpad` in [`toucan_right.overlay`](boards/shields/toucan/toucan_right.overlay). Swipe shortcuts live in `swipe_button_mapper` in [`toucan.dtsi`](boards/shields/toucan/toucan.dtsi). These settings take effect after rebuilding and flashing.

## License

The code in this repo is available under the MIT license.

The included shield nice_view_gem is modified from https://github.com/M165437/nice-view-gem licensed under the MIT License.

The linked trackpad module is based on https://github.com/geeksville/zmk_driver_azoteq

ZMK code snippets are taken from the ZMK documentation under the MIT license.

The embedded font QuinqueFive is designed by GGBotNet, licensed under under the SIL Open Font License, Version 1.1.

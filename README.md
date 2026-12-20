# Mom’s Toucan2

[Keyboard map](#keyboard-map) · [Excel shortcuts](#excel-shortcuts) · [First-time setup](#first-time-setup) · [Change a key](#change-a-key) · [Install firmware](#build-and-install-firmware)

## Keyboard map

[Typing](#typing) · [Numpad](#numpad) · [Navigation](#navigation) · [Symbols, settings and mouse](#more-layers)

**Tap NUM** to switch between typing and numbers. **Hold NAV** to move around a spreadsheet. Release NAV to return to wherever you started. The left display shows the active layer.

The large label shows what a key does now. A small label in the corner shows where to find it on the typing layer. Click any map to enlarge it.

### Typing

![ABC. QWERTY with Tab, Ctrl and Shift on the left edge. Left thumbs are Windows or Command, NAV and Space. Right thumbs are Enter, NUM and Alt.](maps/abc.svg)

**ABC** is the everyday layout. Use Ctrl for Windows shortcuts. On a Mac, use the Windows key as Command and Alt as Option. The punctuation on these maps assumes a US English keyboard layout.

### Numpad

![NUM. U I O type 7 8 9, J K L type 4 5 6, and N M comma period type 0 1 2 3. Slash types the decimal point.](maps/num.svg)

- **For a column of figures**, tap and release the middle right thumb key. The display shows **NUM**. Tap it again to return to **ABC**.
- **For a quick number**, hold NUM while typing the digits, then release it. The keyboard uses ordinary digit keys, so the computer’s Num Lock setting can stay as it is.
- **For a row of figures**, press Tab between cells and Enter after the last one. For example, type `12.50`, Tab, `3`, Enter. The decimal point is on the **/** key. [Excel data entry guide](https://support.microsoft.com/en-us/excel/enter-data-manually-in-worksheet-cells)

### Navigation

![NAV. I moves up, J K L move left, down and right. A is Ctrl, S is Shift, D is Command or Windows, F is Alt, and G is Ctrl plus Shift.](maps/nav.svg)

Hold the middle left thumb key. The **5** key becomes **↓** and the **8** key becomes **↑**. If you locked NUM, release NAV to keep entering numbers. For a formula like `=A1+B1`, switch back to ABC for the letters or select cells with the arrows while editing.

### Excel shortcuts

These shortcuts are for Excel on Windows. The key names below refer to the **typing** map. Hold NAV first and keep it down while pressing the other keys.

| What you want to do | Keys |
| --- | --- |
| Move one cell | NAV + I ↑, J ←, K ↓ or L → |
| Jump to the edge of a block of data | NAV + A + arrow |
| Extend a selection one cell | NAV + S + arrow |
| Select to the edge of the data | NAV + G + arrow |
| Select a column or row | NAV + A + Space or NAV + S + Space |
| Previous or next worksheet | NAV + N or NAV + M |
| Edit the current cell (F2) | NAV + Q |
| Cycle a reference like `A1` through `$A$1`, `A$1` and `$A1` (F4) | NAV + W while editing a reference |
| Insert today’s date | NAV + E |
| Clear selected cell contents | NAV + P (Delete) |

**Q, W and E** also give you F2, F4 and today’s date directly in NUM. On the Mac, use **NAV + D** for Command and **NAV + S + D + arrow** to extend a selection to the edge of the data. [Excel shortcuts for Windows and Mac](https://support.microsoft.com/en-gb/accessibility/excel/keyboard-shortcuts-in-excel)

### More layers

<details>
<summary><strong>SYM · Symbols</strong> — hold NAV, then hold Alt</summary>

![Symbols. The top row contains exclamation mark through closing parenthesis. Brackets, braces and slashes are on the right.](maps/sym.svg)

Hold the middle left thumb key first, then the outer right thumb key. Tap a symbol and release both thumbs. A dash marks an unused key.

</details>

<details>
<summary><strong>SYS · Bluetooth, volume and function keys</strong> — hold NAV, then hold NUM</summary>

![Settings. A through G select Bluetooth profiles 1 through 5. Backspace clears the selected profile. Z unlocks Studio. N, M and comma control volume.](maps/sys.svg)

Hold NAV first, then NUM. The top letter row gives you F1 through F10. H and J give you F11 and F12. **Clear** forgets the active Bluetooth pairing. A dash marks an unused key.

</details>

<details>
<summary><strong>MOU · Mouse buttons</strong> — touch the trackpad</summary>

![Mouse. The left thumbs are middle, left and right click. The right thumbs are left, right and middle click.](maps/mou.svg)

Slide one finger to move the pointer or two to scroll. Touching the pad turns the six thumbs into mouse buttons. The dots keep the keys from the layer underneath. Lift your finger before using the thumb keys for typing again.

NUM keeps normal pointer movement. Hold NAV or SYM for single-finger scrolling. Pinch zoom and three-finger shortcuts use Windows key combinations, including when connected to the Mac.

</details>

## First-time setup

1. Turn on both halves. Connect the **left** half to the computer with a USB data cable. Open a text editor and type with both hands. The right half sends its keys through the left half.
2. Try tapping NUM and typing **J K L**. You should see **456**. Hold NAV to move the cursor, release NAV and type **J K L** again. Tap NUM once more to get back to letters.
3. For Bluetooth, unplug USB and keep both halves powered. **Hold NAV first, then hold NUM** until the display shows **SYS**. Tap **A** for profile 1, release both thumbs, then select **Toucan** in Windows Bluetooth settings.
4. On the MacBook, repeat with **S** for profile 2. To switch back to Windows, hold NAV then NUM and tap A. The other profiles are D, F and G.
5. If a device stops reconnecting, forget **Toucan** on that device. Select its profile on the keyboard. Hold NAV then NUM and tap **Backspace** to clear only that pairing. Pair again.

## Change a key

### On the keyboard with ZMK Studio

1. Connect the left half over USB. Open [ZMK Studio](https://zmk.studio/) in Chrome or Edge, choose **Connect** and select the Toucan’s USB serial device.
2. Hold NAV, then hold NUM, tap **Z** and release both thumbs to unlock editing.
3. Choose a layer and a key. For example, on **ABC**, select **Esc**, choose **Key Press**, then choose **Delete**. Save and try it in a text editor. To undo just that change, assign **Escape** to the same position and save again.
4. Keep the NAV, SYS and Studio unlock keys reachable. Studio saves changes on the keyboard. The diagrams here show the firmware defaults. [ZMK Studio guide](https://v0-3-branch.zmk.dev/docs/features/studio)

**If a new layout doesn’t appear after flashing**, your previous Studio settings may still be active. Unlock using the shortcut in your saved layout (NAV + Z on the original layout). Choose **Restore Stock Settings** in Studio to discard saved remaps and use the newly installed firmware layout.

### In GitHub for changes you want to keep in the source

1. Sign in and open [`config/toucan.keymap`](config/toucan.keymap) on **mom-toucan**. If you only have read access, choose **Fork → Create a new fork**, clear **Copy the `main` branch only**, then switch to **mom-toucan** in your fork.
2. Click the pencil icon and find the layer, such as `base` for ABC. Each of the first three rows contains six keys per hand. The last row has three thumb keys per hand.
3. Replace one binding in place. For example, change `&kp ESC` at the end of the third row of `base` to `&kp DEL`. Keep all 42 positions. `&kp` sends a key, `&mo NAV` holds navigation, and `&trans` uses the layer underneath. [ZMK keycodes](https://v0-3-branch.zmk.dev/docs/keymaps/list-of-keycodes)
4. Choose **Commit changes…**, describe your change and commit to your branch. Build and install the new firmware using the steps below. Your edits take effect after flashing.

To refresh the diagrams from a local checkout, run `python3 maps/generate.py` with Python 3.10 or newer and commit the updated SVG files. The generator reads [the physical layout](config/toucan.json) and [the keymap](config/toucan.keymap).

## Build and install firmware

### Install the Excel layout

Download both files below and follow [Flash the two halves](#flash-the-two-halves). These files contain the Excel layout shown here. For your own edits, use one of the build options below.

**[Left half · UF2](firmware/toucan2-mom-left.uf2?raw=true)** · **[Right half · UF2](firmware/toucan2-mom-right.uf2?raw=true)**

### Download a custom build from GitHub

1. Open **Actions** in the repository you edited, select **Build ZMK firmware** and open the run for your commit on **mom-toucan**. With Actions enabled, GitHub builds after each push. If the Actions tab asks to enable workflows, a repository owner can click **Enable workflows**. If there’s no run for your commit, use **Run workflow**, select **mom-toucan**, and start the build.
2. Wait for a green check. While signed in, download **firmware** from the run’s **Artifacts** section and unzip it. Keep a copy of a working build so you can go back to it later. [GitHub artifact guide](https://docs.github.com/en/actions/how-tos/manage-workflow-runs/download-workflow-artifacts)

### Build locally with Nushell and Docker

Install [Nushell](https://www.nushell.sh/book/installation.html) and [Docker Engine](https://docs.docker.com/engine/install/) on Linux. With Docker running and accessible to your account, run this from your checkout of the **mom-toucan** branch.

```nu
nu build.nu
```

The first run downloads the ZMK build image and dependencies. The script reads your current local keymap and writes `.build/firmware/toucan2-mom-left.uf2` and `.build/firmware/toucan2-mom-right.uf2`. After a successful setup, use `nu build.nu --offline` to rebuild with the cached image and dependencies.

### Flash the two halves

Use both files from the same build. If you've made changes in ZMK Studio, take screenshots of your custom layers before updating. Keep a copy of your last working firmware so you can flash it again if needed.

1. Connect the **left** half with a USB data cable and quickly press its reset button twice. A removable drive should appear.
2. Copy **`toucan2-mom-left.uf2`** onto that drive. If you used an Actions ZIP, pick the file starting with `toucan_left`. The drive should disappear as the controller restarts.
3. Connect the **right** half and repeat with **`toucan2-mom-right.uf2`** or the file starting with `toucan_right` from the Actions ZIP.
4. With both halves powered, test letters, space, arrows and the trackpad over USB through the left half first. Then test Bluetooth.

If a GitHub Actions download includes a `settings_reset` file, save it for troubleshooting. It erases stored settings, including Bluetooth pairings. If the halves stop talking to each other after flashing, first check that both are powered and that each received its own file. [ZMK flashing guide](https://v0-3-branch.zmk.dev/docs/user-setup#flashing-uf2-files) · [Split pairing troubleshooting](https://v0-3-branch.zmk.dev/docs/troubleshooting/connection-issues)

## Other settings

- Per-half settings such as sleep time and display style live in [`toucan_left.conf`](boards/shields/toucan/toucan_left.conf) and [`toucan_right.conf`](boards/shields/toucan/toucan_right.conf).
- To change trackpad sensitivity or scroll direction, look for `tps43_trackpad` in [`toucan_right.overlay`](boards/shields/toucan/toucan_right.overlay). Swipe shortcuts live in `swipe_button_mapper` in [`toucan.dtsi`](boards/shields/toucan/toucan.dtsi). These settings take effect after rebuilding and flashing.

## License

The code in this repo is available under the MIT license.

The included shield nice_view_gem is modified from https://github.com/M165437/nice-view-gem licensed under the MIT License.

The linked trackpad module is based on https://github.com/geeksville/zmk_driver_azoteq

ZMK code snippets are taken from the ZMK documentation under the MIT license.

The embedded font QuinqueFive is designed by GGBotNet, licensed under the SIL Open Font License, Version 1.1.

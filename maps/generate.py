"""Draw GitHub-ready diagrams from the Toucan's physical layout and ZMK bindings."""

import json
import re
from html import escape
from pathlib import Path

HERE = Path(__file__).resolve().parent
CONFIG = HERE.parent / "config"
KEYS = {
    "TAB": "Tab", "BSPC": "Bksp", "LCTRL": "Ctrl", "LSHFT": "Shift",
    "LALT": "Alt", "LGUI": "Win/⌘", "RET": "Enter", "SPACE": "Space",
    "ESC": "Esc", "DEL": "Del", "LC(SEMI)": "Date", "LC(LSHFT)": "Ctrl+⇧",
    "LC(PG_UP)": "Prev", "LC(PG_DN)": "Next", "PG_UP": "PgUp", "PG_DN": "PgDn",
    "HOME": "Home", "END": "End", "LEFT": "←", "RIGHT": "→", "UP": "↑", "DOWN": "↓",
    "C_VOL_DN": "Vol−", "C_MUTE": "Mute", "C_VOL_UP": "Vol+",
    "SEMI": ";", "SQT": "'", "DQT": '"', "FSLH": "/", "BSLH": chr(92),
    "COMMA": ",", "DOT": ".", "COLON": ":", "EXCL": "!", "AT": "@", "HASH": "#",
    "DLLR": "$", "PRCNT": "%", "CARET": "^", "AMPS": "&", "STAR": "*",
    "LPAR": "(", "RPAR": ")", "MINUS": "−", "PLUS": "+", "EQUAL": "=",
    "LBKT": "[", "RBKT": "]", "LBRC": "{", "RBRC": "}", "LT": "<", "GT": ">",
    "QMARK": "?", "TILDE": "~", "UNDER": "_", "PIPE": "|", "GRAVE": chr(96),
}
ACTIONS = {
    "&num_lock NUM NUM": "NUM", "&tog NUM": "NUM", "&none": "—",
    "&studio_unlock": "Studio", "&bt BT_CLR": "Clear",
    "&mkp LCLK": "Left", "&mkp RCLK": "Right", "&mkp MCLK": "Mid",
}
# Keycap fill, outline and ink
COLORS = {
    "plain": ("#f4f6f8", "#ccd3db", "#202c3a"),
    "primary": ("#deedff", "#74aff7", "#114782"),
    "accent": ("#ffebd9", "#f3a066", "#853909"),
    "active": ("#164d84", "#164d84", "#ffffff"),
    "blank": ("#f8f9fa", "#e6e9ec", "#748294"),
    "clear": ("#ffe6e4", "#ec968c", "#962d25"),
}


def label(binding):
    if binding.startswith("&kp "):
        code = binding[4:]
        if re.fullmatch(r"N[0-9]", code):
            return code[1]
        return KEYS.get(code, code)
    if binding.startswith("&mo "):
        return binding[4:]
    if binding.startswith("&bt BT_SEL "):
        return f"BT {int(binding.split()[-1]) + 1}"
    return ACTIONS[binding]


def read_layers():
    source = (CONFIG / "toucan.keymap").read_text()
    layers = {}
    for name, body in re.findall(r'display-name = "(\w+)";\s+bindings = <([^>]+)>;', source):
        bindings = [" ".join(part.split()) for part in re.findall(r"&[^&]+", body)]
        if len(bindings) != 42:
            raise ValueError(f"{name} has {len(bindings)} bindings")
        labels = []
        for index, binding in enumerate(bindings):
            if binding == "&trans":
                # The settings and symbols thumbs pass through to NAV.
                if name == "MOU":
                    value = "·"
                else:
                    underlying = "NAV" if name in ("SYM", "SYS") else "ABC"
                    value = layers[underlying][index]
            else:
                value = label(binding)
            labels.append(value)
        layers[name] = labels
    return layers


def style(name, value):
    if value in ("·", "—"):
        return "blank"
    if value == "Clear":
        return "clear"
    if value == name:
        return "active"
    if value in ("NAV", "NUM", "SYM", "SYS", "←", "↓", "↑", "→", "Left", "Right", "Mid"):
        return "primary"
    if name == "NUM" and (value.isdigit() or value == "."):
        return "primary"
    if (name == "SYM" and len(value) == 1) or value.startswith("BT "):
        return "primary"
    if value in ("Tab", "Enter", "F2", "F4", "Date", "Prev", "Next", "Studio", "Mute", "Vol−", "Vol+"):
        return "accent"
    if name == "NAV" and value in ("Ctrl", "Shift", "Ctrl+⇧", "Win/⌘", "Alt"):
        return "accent"
    return "plain"


def draw_key(position, name, value, original):
    x, y = (round(100 * position[axis]) for axis in ("x", "y"))
    transform = f"translate({x} {y})"
    if "r" in position:
        rx, ry = (round(100 * position[axis]) for axis in ("rx", "ry"))
        transform = f'rotate({position["r"]} {rx} {ry}) ' + transform
    fill, border, ink = COLORS[style(name, value)]
    parts = [
        f'<g transform="{transform}" fill="{ink}">',
        f'<rect x="4" y="4" width="92" height="92" rx="14" fill="{fill}" stroke="{border}" stroke-width="2"/>',
    ]
    changed = value != original and value not in ("·", "—")
    if changed:
        parts.append(f'<text x="13" y="27" font-size="19">{escape(original)}</text>')
    size = 36 if len(value) == 1 else min(28, 129 // len(value))
    baseline = (61 if changed else 50) + size // 3
    parts.append(f'<text x="50" y="{baseline}" text-anchor="middle" font-size="{size}" font-weight="600">{escape(value)}</text>')
    parts.append("</g>")
    return "".join(parts)


def main():
    layout = json.loads((CONFIG / "toucan.json").read_text())["layouts"]["Default Layout"]["layout"]
    layers = read_layers()
    for name, labels in layers.items():
        svg = [
            '<svg xmlns="http://www.w3.org/2000/svg" viewBox="-16 -16 1432 510" width="1432" height="510" font-family="Arial, sans-serif">',
            f"<title>Toucan2 · {name}</title>",
            '<rect x="-16" y="-16" width="1432" height="510" rx="24" fill="#ffffff"/>',
        ]
        for position, value, original in zip(layout, labels, layers["ABC"], strict=True):
            svg.append(draw_key(position, name, value, original))
        svg.append("</svg>")
        (HERE / f"{name.lower()}.svg").write_text("\n".join(svg) + "\n")


if __name__ == "__main__":
    main()

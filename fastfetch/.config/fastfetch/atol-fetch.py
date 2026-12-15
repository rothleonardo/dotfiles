#!/usr/bin/env python3
"""Draw the Atol system summary: the logo in braille on the left, a short list on the right.

fastfetch supplies the data. This script only does the layout and the formatting.
All text uses the terminal foreground and the accent of the theme, so it follows
the active palette.
"""

import json
import shutil
import subprocess
import sys
from pathlib import Path

GAP = 3  # blank columns between the art and the list
MARGIN = 1  # blank columns left of everything
LABEL = 8  # columns of the labels

PALETTE = Path.home() / ".cache/matugen/colors.json"
TEXT_ART = Path(__file__).resolve().with_name("logo.txt")
MODULES = "title:os:host:kernel:uptime:packages:memory"


def query():
    out = subprocess.run(
        ["fastfetch", "--format", "json", "-s", MODULES],
        capture_output=True, text=True, check=True,
    ).stdout
    return {m["type"]: m["result"] for m in json.loads(out) if "result" in m}


def duration(milliseconds):
    days, minutes = divmod(int(milliseconds) // 60000, 24 * 60)
    hours, minutes = divmod(minutes, 60)
    parts = [f"{days}d" if days else "", f"{hours}h" if days or hours else "", f"{minutes}m"]
    return " ".join(filter(None, parts))


def rows(data):
    """Return (label, value) pairs; a value fastfetch could not read is skipped."""
    mib = 1024 * 1024
    getters = {
        "os": lambda: data["OS"]["prettyName"],
        # Lenovo puts the model in the family and a code in the name.
        "host": lambda: data["Host"].get("family") or data["Host"]["name"],
        "kernel": lambda: data["Kernel"]["release"],
        "uptime": lambda: duration(data["Uptime"]["uptime"]),
        "pkgs": lambda: str(data["Packages"]["all"]),
        "memory": lambda: "{}M / {}M".format(
            data["Memory"]["used"] // mib, data["Memory"]["total"] // mib
        ),
    }
    result = []
    for label, getter in getters.items():
        try:
            result.append((label, getter()))
        except (KeyError, TypeError):
            pass
    return result


def paint(code, text):
    return f"\x1b[{code}m{text}\x1b[0m"


def accent():
    """The accent of the theme, or the official coral of the logo without a palette."""
    try:
        value = json.loads(PALETTE.read_text())["accents"]["primary"].lstrip("#")
        red, green, blue = bytes.fromhex(value)
    except (OSError, KeyError, TypeError, ValueError, AttributeError):
        return 255, 138, 91
    return red, green, blue


def main():
    data = query()
    color = "1;38;2;{};{};{}".format(*accent())
    pairs = rows(data)
    title = data.get("Title", {})
    lines = [paint(color, f"{title.get('userName', '')}@{title.get('hostName', '')}")]
    lines += [paint(color, label.ljust(LABEL)) + value for label, value in pairs]

    art = TEXT_ART.read_text().splitlines()
    art_cols = max(map(len, art))
    list_cols = LABEL + max((len(value) for _, value in pairs), default=0)
    if shutil.get_terminal_size().columns < MARGIN + art_cols + GAP + list_cols:
        art, art_cols = [], 0  # narrow window: the list alone

    # The list sits beside the middle of the logo.
    lines = [""] * (max(0, len(art) - len(lines)) // 2) + lines
    height = max(len(lines), len(art))
    sys.stdout.write("\n")
    for i in range(height):
        left = ""
        if art:
            piece = art[i] if i < len(art) else ""
            left = paint(color, piece.ljust(art_cols)) + " " * GAP
        sys.stdout.write(" " * MARGIN + left + (lines[i] if i < len(lines) else "") + "\n")
    sys.stdout.write("\n")


if __name__ == "__main__":
    main()

"""Draws assets/bye.svg: MandoBug scores while the crowd watches.

The crowd is real. When someone files a bug on my profile, a GitHub Action
runs this and they get a ladybug with their name on it.
"""

import json
import os
from html import escape
from pathlib import Path

HERE = Path(__file__).parent
FANS = HERE / "fans.json"

# Ladybugs really do come in all four
COLORS = {"red": "#dd3b33", "orange": "#f08a3c", "yellow": "#f7cf52", "pink": "#f4a6b4"}

# Seats in the order they fill up, starting with the best view of the goal.
SEATS = [(x, y) for y in (206, 122) for x in (930, 735, 540, 345, 150)]
HEIGHT, BACK_ROW = 336, 84


def main():
    fans = json.loads(FANS.read_text())

    visitor = os.environ.get("VISITOR")
    if visitor:
        fans = seat(fans, visitor, pick_color(os.environ.get("TITLE", "")))
        FANS.write_text(json.dumps(fans, indent=2) + "\n")

    svg = (HERE / "template.svg").read_text()
    crowd = list(draw_crowd(fans))
    full = len(crowd) > 5  # the back row stays hidden until someone needs it
    top = 0 if full else BACK_ROW
    svg = svg.replace("{back_bench}", "M52 141H1026" if full else "")
    svg = svg.replace("{crowd}", "\n  ".join(crowd))
    svg = svg.replace("{top}", str(top)).replace("{height}", str(HEIGHT - top))
    svg = svg.replace("{count}", count(fans))
    (HERE.parent / "assets" / "bye.svg").write_text(svg)
    print(f"{len(fans)} in the crowd")


def pick_color(title):
    """The issue title looks like 'bug: yellow'. Anything else is red."""
    color = title.partition(":")[2].strip().lower()
    return color if color in COLORS else "red"


def seat(fans, name, color):
    """Newest goes first. Filing again moves you back to the front."""
    others = [fan for fan in fans if fan["name"] != name]
    return [{"name": name, "color": color}] + others


def draw_crowd(fans):
    """One open seat, then the newest visitors, then my two students if there's room."""
    crowd = ['<use href="#open"/>' + label("you?")]
    crowd += [ladybug(fan["name"], COLORS[fan["color"]]) for fan in fans]
    crowd += [ladybug(name, COLORS["red"], size=0.7) for name in ("cosine", "sine")]

    for i, ((x, y), fan) in enumerate(zip(SEATS, crowd)):
        delay = i * 37 % 100 / 400  # so they don't all jump at once
        yield f'<g transform="translate({x} {y})" style="--late:{delay}s">{fan}</g>'


def ladybug(name, color, size=1):
    body = f'<use href="#fan" color="{color}" transform="scale({size})"/>'
    return f'<g class="cheer">{body}</g>' + label(name)


def label(name):
    short = name if len(name) <= 13 else name[:12] + "…"
    return f'<text class="name" y="27">{escape(short)}</text>'


def count(fans):
    if not fans:
        return ""
    return f"{len(fans)} bug{'s' if len(fans) > 1 else ''} filed"


if __name__ == "__main__":
    main()

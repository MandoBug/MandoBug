"""Draws assets/banner.svg: a ladybug climbing a vine that grows with my LeetCode progress."""

import json
from bisect import bisect_left
from datetime import date, timedelta
from math import atan2, degrees, dist
from pathlib import Path
from urllib.request import urlopen

SUBMISSIONS = "https://web-production-804c4.up.railway.app/submissions"
HERE = Path(__file__).parent

LEFT, RIGHT = 0, 1120
BOTTOM, TOP = 326, 96
WALK_SECONDS = 7
LEAF_EVERY = 50


def main():
    days = days_i_solved_something_new(get_submissions())
    totals = running_totals(days)
    points = place_on_banner(totals)
    line = smooth_line(points)

    svg = (HERE / "template.svg").read_text()
    svg = svg.replace("{line}", line)
    svg = svg.replace("{leaves}", grow_leaves(points, len(days)))
    svg = svg.replace("{stop}", str(stop_before_flower(points)))
    svg = svg.replace("{solved}", str(len(days)))
    svg = svg.replace("{months}", month_labels(days[0], days[-1]))
    svg = svg.replace("{walk}", str(WALK_SECONDS))
    (HERE.parent / "assets" / "banner.svg").write_text(svg)
    print(f"Drew {len(days)} problems, {days[0]} to {days[-1]}")


def get_submissions():
    with urlopen(SUBMISSIONS, timeout=60) as response:
        return json.load(response)


def days_i_solved_something_new(submissions):
    """One date per problem: the first day I solved it."""
    first = {}
    for s in sorted(submissions, key=lambda s: s["submitted_at"]):
        if s["status"] == "Accepted":
            first.setdefault(s["title_slug"], date.fromisoformat(s["submitted_at"][:10]))
    return sorted(first.values())


def running_totals(days, every=10):
    """How many problems I had solved, checked every 10 days."""
    checks = []
    day = days[0]
    while day < days[-1]:
        checks.append(day)
        day += timedelta(days=every)
    checks.append(days[-1])
    return [(day, sum(d <= day for d in days)) for day in checks]


def place_on_banner(totals):
    first, last = totals[0][0], totals[-1][0]
    most = totals[-1][1]
    return [
        (across(day, first, last), BOTTOM - (BOTTOM - TOP) * total / most)
        for day, total in totals
    ]


def across(day, first, last):
    return LEFT + (RIGHT - LEFT) * (day - first).days / (last - first).days


def smooth_line(points):
    """A curve through every point that never dips, since totals only go up."""
    slopes = [(y2 - y1) / (x2 - x1) for (x1, y1), (x2, y2) in zip(points, points[1:])]
    tilt = [slopes[0]]
    for a, b in zip(slopes, slopes[1:]):
        tilt.append(2 * a * b / (a + b) if a * b > 0 else 0)
    tilt.append(slopes[-1])

    path = f"M{points[0][0]:.1f} {points[0][1]:.1f}"
    for i, ((x1, y1), (x2, y2)) in enumerate(zip(points, points[1:])):
        third = (x2 - x1) / 3
        path += (
            f"C{x1 + third:.1f} {y1 + third * tilt[i]:.1f}"
            f" {x2 - third:.1f} {y2 - third * tilt[i + 1]:.1f}"
            f" {x2:.1f} {y2:.1f}"
        )
    return path


def grow_leaves(points, solved):
    """A leaf for every 50 problems, on alternating sides, as the ladybug walks by."""
    walked = distances(points)
    leaves = ""
    for n in range(LEAF_EVERY, solved, LEAF_EVERY):
        y = BOTTOM - (BOTTOM - TOP) * n / solved
        i = bisect_left(points, -y, key=lambda p: -p[1])
        (x1, y1), (x2, y2) = points[i - 1], points[i]
        part = (y - y1) / (y2 - y1)
        x = x1 + part * (x2 - x1)
        when = WALK_SECONDS * (walked[i - 1] + part * (walked[i] - walked[i - 1])) / walked[-1]
        side = 1 if n % (2 * LEAF_EVERY) else -1
        tilt = degrees(atan2(y2 - y1, x2 - x1))
        leaves += (
            f'<g transform="translate({x:.0f} {y:.0f}) rotate({tilt:.0f}) scale(1 {side})">'
            f'<use href="#leaf" class="leaf" style="animation-delay:{when:.1f}s"/></g>'
        )
    return leaves


def stop_before_flower(points, gap=88):
    """How far along the vine to walk, so he stops just under the flower."""
    return round(1 - gap / distances(points)[-1], 3)


def distances(points):
    """How long the vine is at each point."""
    total = [0]
    for a, b in zip(points, points[1:]):
        total.append(total[-1] + dist(a, b))
    return total


def month_labels(first, last):
    labels = ""
    month = first.replace(day=1)
    while month <= last:
        x = across(month, first, last)
        if month.month in (1, 5, 9) and 40 < x < RIGHT - 40:
            text = month.strftime("%b %Y")
            labels += f'<text x="{x:.0f}" y="367">{text}</text>'
        month = (month + timedelta(days=32)).replace(day=1)
    return labels


if __name__ == "__main__":
    main()

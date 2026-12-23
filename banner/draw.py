"""Draws assets/banner.svg: a ladybug climbing my real LeetCode progress."""

import json
from datetime import date, timedelta
from pathlib import Path
from urllib.request import urlopen

SUBMISSIONS = "https://web-production-804c4.up.railway.app/submissions"
HERE = Path(__file__).parent

LEFT, RIGHT = 0, 1120
BOTTOM, TOP = 292, 92
WALK_SECONDS = 7


def main():
    days = days_i_solved_something_new(get_submissions())
    totals = running_totals(days)
    line = smooth_line(place_on_banner(totals))

    svg = (HERE / "template.svg").read_text()
    svg = svg.replace("{line}", line)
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


def month_labels(first, last):
    labels = ""
    month = first.replace(day=1)
    while month <= last:
        x = across(month, first, last)
        if month.month in (1, 5, 9) and 40 < x < RIGHT - 40:
            text = month.strftime("%b %Y")
            labels += f'<text x="{x:.0f}" y="322">{text}</text>'
        month = (month + timedelta(days=32)).replace(day=1)
    return labels


if __name__ == "__main__":
    main()

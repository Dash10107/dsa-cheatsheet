"""
Exact integer 2D Computational Geometry primitives.

Uses integer arithmetic throughout to avoid floating-point precision bugs.
Includes:
- `cross`, `dot`, `orient`
- `on_segment`, `segments_intersect`
- `polygon_area_2x` (Shoelace formula returning 2 * area)
- `convex_hull` (Andrew's Monotone Chain, O(N log N))
"""

from __future__ import annotations

Point = tuple[int, int]


def cross(o: Point, a: Point, b: Point) -> int:
    """Signed 2D cross product (a - o) x (b - o). >0 CCW, <0 CW, 0 collinear."""
    return (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0])


def dot(o: Point, a: Point, b: Point) -> int:
    """2D dot product (a - o) . (b - o)."""
    return (a[0] - o[0]) * (b[0] - o[0]) + (a[1] - o[1]) * (b[1] - o[1])


def orient(a: Point, b: Point, c: Point) -> int:
    """Return +1 if a->b->c turns left (CCW), -1 if right (CW), 0 if collinear."""
    v = cross(a, b, c)
    return 1 if v > 0 else (-1 if v < 0 else 0)


def on_segment(a: Point, b: Point, p: Point) -> bool:
    """True iff point `p` lies on closed segment AB."""
    return (
        cross(a, b, p) == 0
        and min(a[0], b[0]) <= p[0] <= max(a[0], b[0])
        and min(a[1], b[1]) <= p[1] <= max(a[1], b[1])
    )


def segments_intersect(a: Point, b: Point, c: Point, d: Point) -> bool:
    """True iff closed segments AB and CD intersect (including endpoints / overlap)."""
    o1 = orient(a, b, c)
    o2 = orient(a, b, d)
    o3 = orient(c, d, a)
    o4 = orient(c, d, b)
    if o1 != o2 and o3 != o4:
        return True
    return (
        (o1 == 0 and on_segment(a, b, c))
        or (o2 == 0 and on_segment(a, b, d))
        or (o3 == 0 and on_segment(c, d, a))
        or (o4 == 0 and on_segment(c, d, b))
    )


def polygon_area_2x(pts: list[Point]) -> int:
    """Return twice the absolute area of a simple polygon (exact integer)."""
    n = len(pts)
    if n < 3:
        return 0
    total = 0
    for i in range(n):
        x1, y1 = pts[i]
        x2, y2 = pts[(i + 1) % n]
        total += x1 * y2 - x2 * y1
    return abs(total)


def convex_hull(points: list[Point], include_collinear: bool = False) -> list[Point]:
    """
    Andrew's Monotone Chain convex hull in O(N log N).
    Returns vertices in counter-clockwise order without duplicating the start vertex.
    """
    pts = sorted(set(points))
    if len(pts) <= 1:
        return pts

    def bad_turn(o: Point, a: Point, b: Point) -> bool:
        c = cross(o, a, b)
        return c < 0 if include_collinear else c <= 0

    lower: list[Point] = []
    for p in pts:
        while len(lower) >= 2 and bad_turn(lower[-2], lower[-1], p):
            lower.pop()
        lower.append(p)

    upper: list[Point] = []
    for p in reversed(pts):
        while len(upper) >= 2 and bad_turn(upper[-2], upper[-1], p):
            upper.pop()
        upper.append(p)

    if include_collinear and len(lower) == len(pts):
        return lower
    return lower[:-1] + upper[:-1]


if __name__ == "__main__":
    hull = convex_hull([(0, 0), (2, 0), (2, 2), (0, 2), (1, 1), (1, 0)])
    assert hull == [(0, 0), (2, 0), (2, 2), (0, 2)]
    assert polygon_area_2x(hull) == 8
    assert segments_intersect((0, 0), (2, 2), (0, 2), (2, 0))
    print("geometry smoke test passed.")

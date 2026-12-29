"""Exact finite search for MathGKM.Markov.Conjecture63. Run with python-flint."""
import argparse
import json
from math import gcd

import flint
from flint import fmpz_poly

DIRECTIONS = {"horizontal": (1, 0), "vertical": (0, 1), "diagonal": (1, -1)}


def direct(path):
    """Replay a small path using sparse bivariate polynomials over Python ints."""
    lo = (0, 1, {(0, 0): 1})
    hi = (1, 1, {(1, 0): 1, (0, 1): 1})
    mid = (1, 2, {(2, 0): 1, (1, 1): 2, (0, 2): 1, (1, 0): 1})
    for turn in path:
        (a, b, p), (_, _, r) = (lo, hi) if turn == "L" else (hi, lo)
        c, d, q = mid
        out = {}
        for (i, j), x in p.items():
            for (k, l), y in q.items():
                for di, dj in [(0, 0), (0, 1), (1, 0)]:
                    key = i + k + di, j + l + dj
                    out[key] = out.get(key, 0) + x * y
        for (i, j), x in r.items():
            key = i + a, j + b
            out[key] = out.get(key, 0) - x
        if turn == "L":
            hi = mid
        else:
            lo = mid
        mid = (a + c, b + d, {k: v for k, v in out.items() if v})
    return mid


def labels(bound):
    """Substitution U=t, V=t^bound. The degree bound prevents collisions."""
    u = fmpz_poly([0, 1])
    v = u**bound
    lo = 0, 1, u**0
    hi = 1, 1, u + v
    yield None, lo
    yield None, hi

    def visit(path, lo, mid, hi):
        yield path, mid
        a, b, p = mid
        expanded = p + p.left_shift(1) + p.left_shift(bound)
        for turn, (c, d, q), (_, _, r) in [("L", lo, hi), ("R", hi, lo)]:
            if a + b + c + d <= bound:
                child = a + c, b + d, expanded * q - r.left_shift(c + bound * d)
                if turn == "L":
                    yield from visit(path + turn, lo, child, mid)
                else:
                    yield from visit(path + turn, mid, child, hi)

    yield from visit("", lo, (1, 2, (u + v)**2 + u), hi)


def search(bound):
    stats = {name: dict(triples=0, equalities=0, violations=0) for name in DIRECTIONS}
    best = {}
    seen = set()
    zeros = negatives = positions = cross_checked = 0
    for path, (a, b, p) in labels(bound):
        assert (a, b) not in seen
        seen.add((a, b))
        coeffs = p.coeffs()
        if path is not None and a + b <= 15:
            decoded = {(k % bound, k // bound): int(x) for k, x in enumerate(coeffs) if x}
            assert direct(path) == (a, b, decoded)
            cross_checked += 1
        n = a + b - 1
        # All rows include every point from the sloping lower edge to i+j=n.
        first = [max(0, a - (a * j) // b) for j in range(n + 1)]
        coeffs.extend([0] * ((n + 1) * bound - len(coeffs)))
        for j, start in enumerate(first):
            row = coeffs[bound*j + start:bound*j + n - j + 1]
            positions += len(row)
            zeros += row.count(0)
            negatives += sum(x < 0 for x in row)

        for name, (di, dj) in DIRECTIONS.items():
            counts = stats[name]
            stride = di + bound * dj
            best_num, best_den, witness = best.get(name, (0, 1, None))
            for j in range(abs(dj), n + 1 - abs(dj)):
                # (i,j) is the center. Intersect the three translated row intervals.
                start = max(first[j], first[j-dj] + di, first[j+dj] - di)
                end = n - j - abs(di + dj)
                if start > end:
                    continue
                counts["triples"] += end - start + 1
                for k in range(j*bound + start, j*bound + end + 1):
                    left, center, right = coeffs[k-stride], coeffs[k], coeffs[k+stride]
                    square = center * center
                    prod = left * right
                    if square <= prod:
                        if square == prod:
                            counts["equalities"] += 1
                        else:
                            counts["violations"] += 1
                            counts.setdefault("first_violation", [path, a, b, k % bound, j,
                                               list(map(int, (left, center, right)))])
                    if square and prod * best_den > best_num * square:
                        best_num, best_den = prod, square
                        witness = dict(a=a, b=b, path=path, center=[k % bound, j],
                                       coefficients=list(map(int, (left, center, right))))
            best[name] = best_num, best_den, witness

    expected = {(0, 1), (1, 1)} | {(a, b) for b in range(2, bound)
                                   for a in range(1, min(b, bound + 1 - b)) if gcd(a, b) == 1}
    assert seen == expected
    for name in DIRECTIONS:
        stats[name]["largest_neighbor_product_over_center_squared"] = best[name][2]
    return dict(max_a_plus_b=bound, labels_including_endpoints=len(seen),
                sparse_replays_through_sum_15=cross_checked, polygon_points=positions,
                zero_coefficients=zeros, negative_coefficients=negatives, directions=stats,
                python_flint=flint.__version__)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("bound", type=int, default=128, nargs="?")
    args = parser.parse_args()
    if not 15 <= args.bound <= 192:
        parser.error("choose 15 <= bound <= 192")
    print(json.dumps(search(args.bound), indent=2))

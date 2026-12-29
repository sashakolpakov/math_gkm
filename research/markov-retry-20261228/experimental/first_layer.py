"""Exact bounded check of (19) in ../independent/first-layer.md.

Run python3 -B first_layer.py with python-flint and assertions enabled.
Scope: all reduced 0<a<b with a+b<=80 and 1<=b-a<=12. Check every
polygon point with 0<=D<a and 1<=s<=g, and all triples satisfying (18).
The isolated s=0 vertex (a,0) is outside (19). This is a finite test of
the formula and comparisons, without a proof for unbounded labels.

Result: 276 labels and 5,135 exact formula matches. All 2,582 diagonal
triples were strict. Of these, 2,054 are on the three specified lines,
733 meet the large-index bound, 722 meet both, and 517 meet neither.
The 11 large-index cases outside the three lines exercise that separate
sufficient condition. The additional lines of ../independent/complement.md
include 1,119 triples on s=1 and 493 on s=2, adding 287 previously
uncovered cases. This leaves 230 tested triples outside all three criteria.
"""
from collections import Counter
from functools import lru_cache
from math import comb, gcd

from search import labels

BOUND = 80
GAP = 12


@lru_cache(None)
def subsets(g, residue):
    """Enumerate cyclic binary input states, scoring transitions directly."""
    counts = Counter()
    for mask in range(1, 1 << g):
        s = mask.bit_count()
        k = exponent = 0
        for y in range(g):
            current = (mask >> y) & 1
            following = (mask >> ((y + 1) % g)) & 1
            r = residue * y % g
            if current > following:
                k += 1
                exponent += r
            elif current < following:
                exponent += g - r
        assert exponent % g == (residue * s) % g
        counts[s, k, exponent // g] += 1
    return counts


@lru_cache(None)
def formula(g, residue, s, ell):
    """Binomial expansions of both factors in each summand of (19)."""
    total = 0
    for (size, k, h), count in subsets(g, residue).items():
        if size != s:
            continue
        for t in range(min(2 * (s - k), ell - h) + 1):
            total += (count * 4**k * comb(2 * (s - k), t)
                      * comb(ell - h - t + 2*s - 1, 2*s - 1))
    return total


def verify():
    if not __debug__:
        raise RuntimeError("Assertions must be enabled")
    seen = set()
    summary = Counter()
    for path, (a, b, raw) in labels(BOUND):
        g = b - a
        if path is None or g > GAP:
            continue
        assert (a, b) not in seen
        seen.add((a, b))
        # The raw recurrence in search.py substitutes u=t and v=t^BOUND.
        # Each u exponent is <BOUND, so distinct coefficients never overlap.
        layer = {}
        for i in range(a + b):
            for j in range(a + b - i):
                D = b*i + a*j - a*b
                if not 0 <= D < a or (i, j) == (a, 0):
                    continue
                s = i + j - a
                assert 1 <= s <= g
                pred = formula(g, a % g, s, D // g)
                observed = int(raw[i + BOUND*j])
                assert pred == observed, (a, b, i, j, pred, observed)
                layer[i, j] = observed
                summary["points"] += 1
        for (i, j), center in layer.items():
            D = b*i + a*j - a*b
            if i == 0 or j == 0 or D < g or D + g >= a:
                continue
            left, right = layer[i-1, j+1], layer[i+1, j-1]
            assert center**2 > left*right, (a, b, i, j, left, center, right)
            s = i + j - a
            at_top = s >= g - 2
            gap = D // g - 2*s
            far = gap >= 0 and gap**2 >= (2*s)**3
            summary["triples"] += 1
            summary["three_lines"] += int(at_top)
            summary["large_index"] += int(far)
            summary["both"] += int(at_top and far)
            summary["neither"] += int(not (at_top or far))
            summary["s1"] += int(s == 1)
            summary["s2"] += int(s == 2)
            summary["complement_only"] += int(s <= 2 and not (at_top or far))
            summary["remaining"] += int(s > 2 and not (at_top or far))
            if g <= 5:
                assert s <= 2 or at_top
    expected = {(a, a+g) for g in range(1, GAP+1) for a in range(1, BOUND)
                if 2*a + g <= BOUND and gcd(a, g) == 1}
    assert seen == expected
    assert len(seen) == 276
    assert summary == Counter(points=5135, triples=2582, three_lines=2054,
                              large_index=733, both=722, neither=517,
                              s1=1119, s2=493, complement_only=287, remaining=230)
    print(len(seen), "labels", dict(summary))


if __name__ == "__main__":
    verify()

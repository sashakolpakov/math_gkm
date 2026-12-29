"""Cross-check totals from lattice geometry and replay reported extremal paths."""
import json
from math import comb, gcd
from pathlib import Path

from search import direct


def check_spines():
    for k in range(1, 24):
        left = {(0, k + 1): 1}
        for i in range(1, k + 2):
            for j in range(k + 2 - i):
                left[i, j] = comb(k - j, i - 1) * comb(i + j, i)
        assert left == direct("L" * (k - 1))[2]
        right = {(k, 0): 1}
        for s in range(1, k + 1):
            for j in range(k - s + 1):
                for z in range(2 * s + 1):
                    key = k + s - j - z, j + z
                    term = comb(k - j, s) * comb(s + j - 1, s - 1) * comb(2*s, z)
                    right[key] = right.get(key, 0) + term
        assert right == direct("R" * (k - 1))[2]
    print("Both formulas match direct coefficient tables through k = 23.")


def check(result):
    bound = result["max_a_plus_b"]
    labels, points, axial, diagonal = 2, 3, 0, 0
    for b in range(2, bound):
        for a in range(1, b):
            if gcd(a, b) != 1 or a + b > bound:
                continue
            n = a + b - 1
            p = (n+1)*(n+2)//2 - (a+1)*(b+1)//2 + 1
            labels += 1
            points += p
            axial += p - 2*(n+1) + 1 + (a == 1)
            diagonal += p - 2*b + 1
    assert labels == result["labels_including_endpoints"]
    assert points == result["polygon_points"]
    for name, count, dx, dy in [("horizontal", axial, 1, 0),
                                ("vertical", axial, 0, 1),
                                ("diagonal", diagonal, 1, -1)]:
        stats = result["directions"][name]
        assert stats["triples"] == count
        w = stats["largest_neighbor_product_over_center_squared"]
        a, b, p = direct(w["path"])
        assert (a, b) == (w["a"], w["b"])
        i, j = w["center"]
        coeffs = []
        for shift in (-1, 0, 1):
            x, y = i + shift*dx, j + shift*dy
            assert min(x, y) >= 0 and a*b <= b*x+a*y and x+y <= a+b-1
            coeffs.append(p.get((x, y), 0))
        assert coeffs == w["coefficients"]
    print(f"Matched {labels} labels, {points} points, {2*axial+diagonal} triples and three witnesses.")


if __name__ == "__main__":
    check(json.loads(Path(__file__).with_name("result.json").read_text()))
    check_spines()

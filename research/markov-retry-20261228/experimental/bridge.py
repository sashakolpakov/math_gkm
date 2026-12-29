"""Check the normal-direction trace identity in entropy.md with exact integers.

This check uses only the Python standard library. The evaluations check the
algebra in the paper proof. They do not certify any asymptotic estimate.
"""

from math import gcd


def numerator(path, u, v):
    lo, hi = (0, 1, 1), (1, 1, u + v)
    mid = (1, 2, (u + v)**2 + u)
    for right in path:
        (a, b, p), (_, _, r) = (hi, lo) if right else (lo, hi)
        c, d, q = mid
        child = a+c, b+d, (1+u+v)*p*q - u**a*v**b*r
        lo, mid, hi = (mid, child, hi) if right else (lo, child, mid)
    return mid


def check_word(path, word):
    m = len(word)
    a, b = word.count("C"), word.count("A")
    heights = [(a*j) % m for j in range(m)]
    assert sorted(heights) == list(range(m))
    assert word == "".join("A" if h < b else "C" for h in heights)
    # t = T^m clears all fractional exponents. The trace identity is
    # algebraic even when T > 1. No analytic bound is tested at these T.
    for T in (2, 3):
        u, v = T**b, T**a
        i, j, p = numerator(path, u, v)
        assert (i, j) == (a, b)
        w, x, y, z = 1, 0, 0, 1
        for h in heights:
            if h < b:
                A, B, C, D = 1, T**h, T**(b-h), 1+u
            else:
                A, B, C, D = 1+v, T**(h-b), T**(m-h), 1
            w, x, y, z = w*A+x*C, w*B+x*D, y*A+z*C, y*B+z*D
        assert (w+z)*T**(a*b) == (1+u+v)*p, (a, b, T)
    return a, b


def check(bound=128):
    pending = [((), "A", "AC")]
    seen = set()
    while pending:
        path, lo, hi = pending.pop()
        word = lo + hi
        if len(word) > bound:
            continue
        label = check_word(path, word)
        assert label not in seen
        seen.add(label)
        pending.append((path + (False,), lo, word))
        pending.append((path + (True,), word, hi))
    assert seen == {(a, b) for b in range(2, bound) for a in range(1, b)
                    if a+b <= bound and gcd(a, b) == 1}
    print(f"Checked words and two exact trace evaluations for {len(seen)} middle labels.")


if __name__ == "__main__":
    check()

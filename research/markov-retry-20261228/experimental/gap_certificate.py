"""Check every numerator H_s of (19) through a bounded gap, for all residues.

No Lean certificate. The argument justifying the finite check is in
../independent/gaps.md. The default uses only the Python standard library.
"""
from math import comb, gcd

LIMIT = 48


def numerators(g, R):
    """Return H_s in ascending powers for 1 <= s <= g."""
    bits = 3*g + 1
    q = 1 << bits
    pp, pq = (1+q)**2, 4*q
    # Index the entries of the partial matrix product by subset cardinality.
    # The two rows correspond to the two starting states. Columns are P,Q.
    trace = [0]*(g+1)
    for start in (0, 1):
        left, right = [1-start], [start]
        for y in range(g):
            wrap = int((R*y) % g < R)
            common = [t << (bits*wrap) for t in right] + [0]
            new_left, new_right = common.copy(), common.copy()
            for s, value in enumerate(left):
                new_left[s+1] += value*pp
                new_right[s+1] += value*pq
            left, right = new_left, new_right
        for s, value in enumerate(right if start else left):
            trace[s] += value
    assert trace[0] == q**R
    for s in range(1, g+1):
        value, remainder = divmod(trace[s], q**(R-s*R//g))
        assert remainder == 0
        coeffs = []
        for _ in range(2*s+1):
            coeffs.append(value & (q-1))
            value >>= bits
        assert value == 0 and sum(coeffs) == comb(g, s)*4**s
        yield s, coeffs


def check(limit=LIMIT):
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    residues = polynomials = comparisons = 0
    for g in range(1, limit+1):
        for R in range(g):
            if gcd(g, R) != 1:
                continue
            residues += 1
            for s, coeffs in numerators(g, R):
                polynomials += 1
                support = [i for i, c in enumerate(coeffs) if c]
                assert support == list(range(support[0], support[-1]+1)), (g, R, s)
                for x, y, z in zip(coeffs, coeffs[1:], coeffs[2:]):
                    assert y*y >= x*z, (g, R, s, coeffs)
                    comparisons += 1
    print(limit, "maximum gap,", residues, "residue cases,", polynomials,
          "numerators,", comparisons, "comparisons")


if __name__ == "__main__":
    check()

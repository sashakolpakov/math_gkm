# Exact bounded search for Conjecture 6.3

Run in this directory with Python and python-flint (tested with Python 3.14.6 and python-flint 0.9.0). Keep assertions enabled.

```sh
python3 -B search.py 128 > result.json
python3 -B check.py
```

The search follows [the Lean root](../../../MathGKM/Markov.lean) from both endpoint labels and the initial middle label. The empty word denotes 1/2. L and R denote false and true respectively. Every step strictly increases the sum of the middle label, so pruning when the next sum exceeds 128 cannot remove any shorter descendant. The script independently checks the generated labels against all reduced fractions with that bound and rejects duplicates.

## Encoding and checks

Write B for the bound and replace U by t and V by t^B. Each polynomial of label (a,b) has total degree at most a+b−1. This is immediate in the initial frame. If the chosen endpoint has sum e, the other endpoint has sum f and the middle has sum e+f, the product with S has degree at most 2e+f−1 and the subtracted term has degree at most e+f−1. Thus a retained coefficient at (i,j) occupies the unique position i+Bj with 0≤i<B. Integer polynomial operations preserve signs. Sparse multiplication in two variables replays all 35 interior paths with a+b≤15 as a cross-check.

For row j the polygon contains the whole integer interval from max(0,a−⌊aj/b⌋) to a+b−1−j. The code intersects all three translated intervals for each direction to obtain exactly the eligible centers and accesses all three coefficients, including zeros. It compares the two products as integers and also finds the maximum neighbor product divided by the squared center by cross multiplication.

## Independent count

For a reduced interior label put n=a+b−1. The polygon has

    P = (n+1)(n+2)/2 − (a+1)(b+1)/2 + 1

lattice points. Indeed, reflect the rectangle [0,a]×[0,b] through its center. Reflection pairs the points strictly below the line bi+aj=ab with those above. Only the two intercepts lie on it. Subtract the strictly lower points from the large triangle.

Each nonempty line contributes its length minus two, with one added back for singleton lines. There are n+1 horizontal and n+1 vertical lines. Each direction has a singleton at the far tip and one additional singleton if a=1. In detail the horizontal lengths for 0≤j<b decrease weakly to a, then equal n−j+1. For a=1 they decrease strictly through j=b−1. Vertical lengths start at a and increase weakly up to i=a, then decrease strictly to one. For a=1 the first increase is strict. There are b slope −1 lines, one for each sum a through n. Only the first is a singleton, since each successive line gains at least one point. These formulas count both axial directions as P−2(n+1)+1+[a=1] each, and diagonals as P−2b+1. The two endpoints together contribute three points and no triples.

The checker recomputes these totals and directly replays each reported extremal path with sparse bivariate arithmetic. It does not independently recalculate every inequality or certify maximality. This finite experiment gives no conclusion for labels above the bound and has no Lean certificate.

## Result

For a+b≤128 the sweep visited 2,512 labels and 8,642,909 polygon points. Every coefficient there was positive. All 24,753,168 inequalities were strict, comprising 8,215,228 in each axial direction and 8,322,712 diagonally. Both the geometric count and the three witness replays passed. The checker also matched both formulas below to the full coefficient tables for k=1 through 23. The 128 run used 21.81 user CPU seconds and 0.57 system seconds in this environment. The final checker run took 1.47 user CPU seconds and 0.09 system seconds.

## Why the extremal triples are close

The following hand derivations explain the three observed witnesses. They make no priority claim and give no uniform comparison with all other labels. Write u=U, v=V. For the log-concavity arguments, multiplying two nonnegative log-concave sequences term by term preserves log-concavity by multiplication of inequalities. On consecutive indices, a positive sequence is log-concave if its successive ratios are nonincreasing.

### The left spine

Let A_k denote the polynomial of 1/(k+1), with A_0=u+v, A_1=u+(u+v)². Each subsequent left turn gives A_k=(1+u+v)A_{k−1}−vA_{k−2}. Summing gives

    ∑ A_k t^k = (u+v−vt) / ((1−t)(1−vt)−ut).

The u⁰ part is v/(1−vt). For i≥1, geometric expansion of the denominator gives the u^i part as t^{i−1}/((1−t)^i (1−vt)^{i+1}). Thus the coefficient at (i,j) is

    binom(k−j, i−1) binom(i+j, i)    for i≥1, i+j≤k+1.

At i=0 there is just v^{k+1}. These are exactly the polygon positions. Both factors have nonincreasing successive ratios in i at fixed j, and in j at fixed i. For fixed i+j=d≤k, rewrite the factors as binom(k−d+i, k−d+1) and binom(d,i), again log-concave in i. On d=k+1 the sequence is binom(k+1,i), including i=0. This verifies the three inequalities on this spine.

For k=126 the horizontal line j=0 gives the middle triple of binom(126,i−1) centered at i=64, with product/square ratio (63/64)². On i=1 the coefficients are j+1 through j=k. The last triple is (125,126,127), giving ratio 1−1/126². This also rules out any fixed multiplicative separation from equality throughout the conjecture.

### The right spine

Let B_k denote the polynomial of k/(k+1), with B_0=1 and B_1=u+(u+v)². Each subsequent right turn gives B_k=(u+v)(1+u+v)B_{k−1}−uvB_{k−2}. Hence

    ∑ B_k t^k = (1−vt) / ((1−ut)(1−vt)−(u+v)²t)
              = ∑_{s≥0} (u+v)^{2s} t^s / ((1−ut)^{s+1} (1−vt)^s).

In B_k the s=0 term is u^k. For each 1≤s≤k the homogeneous part of degree k+s is

    (u+v)^{2s} ∑_{j=0}^{k−s} binom(k−j,s) binom(s+j−1,s−1) u^{k−s−j} v^j.

The inner coefficient sequence in j is positive with nonincreasing successive ratios, since the ratios of its two factors are (k−j−s)/(k−j) and (s+j)/(j+1). Each multiplication by u+v sends a sequence c to d_j=c_j+c_{j−1}, extending c by zero on both sides. Then

    d_j²−d_{j−1}d_{j+1}
      = (c_j²−c_{j−1}c_{j+1}) + (c_{j−1}²−c_{j−2}c_j)
        + (c_{j−1}c_j−c_{j−2}c_{j+1}).

Every term is nonnegative by the ratio test, or by the zero extension at an endpoint. Positivity on an interval persists. This proves the diagonal inequalities for every B_k.

For s=1 the inner coefficients are k−j. After the two additions the coefficient at (k+1−j,j) equals 4(k+1−j) for 2≤j≤k. With k=63, j=3 and the Lean orientation (1,−1), the resulting triple is (240,244,248), with ratio 1−1/61².

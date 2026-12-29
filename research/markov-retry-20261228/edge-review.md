# Independent review of the sloping-side estimate

I found no substantive gap in [lower-edge.md](independent/lower-edge.md).
My review covers the handwritten argument for the pinned recurrence. It
does not certify a Lean proof, a finite threshold or the entire conjecture.

| File | Reviewed SHA-256 |
| --- | --- |
| `independent/lower-edge.md` | `5c8ec01b17273c07cfdd141f50f1021ef33547bd25c23d75ab90f3676898b079` |
| `independent/bulk.md` | `94054664492e0f2614660454261f8f9ba834b056742c16439286ab0e36b846f7` |
| `MathGKM/Markov.lean` | `8b8408e5cae9822fe0969afd4a70b408d48e69f750dffb88c253dba8ef167dbe` |

## Correspondence and uniformity

I checked the matrix product and endpoint specializations used here.
Multiplication of the endpoint matrices gives the three initial
upper-right entries, and Cayley–Hamilton gives both Lean branches.
After the two outer letters are peeled off, the boundary row and the
remaining transfers contribute one unit of homogeneous degree each.
Projecting to any two of the three counts is an affine lattice bijection
on triples summing to n. Each Lean step exchanges one unit between
distinct counts. It remains nonzero and has entries in {−1,0,1} after
any such projection. On a face with a zero count, either the step stays
on the face and binomial strictness applies, or one neighboring count
is negative and its coefficient vanishes. This includes corners.

Away from those faces and with the stated positive lower bound on δ,
the center is in the strict interior of D, even if its distance to some
other face stays bounded. Vertex support suffices for coercivity. In
(7) one can see δ≤i+j−a directly from

    bi+aj−ab ≤ b(i+j−a),      bi+aj−ab ≥ 0.

The other endpoint of the minimization over s gives exactly
δ√(a²+b²)/a. Hence normalization leaves z bounded above. When both
limiting normalized weights are positive, the original ratio q stays
bounded below, so the estimates starting at (3) give strictness
eventually without needing a lower bound on distance to the other faces.

If x tends to zero, the pure first-state term yields m₁=o(n).
For a dominant v this gives i=o(n). From δ≤i+an/√(a²+b²) and
b≥(n+1)/2, eventually a/n≥ε/4. Thus b/a remains bounded. The
first right step locks the concatenation into the two indicated blocks
ending in C₀, and no joining of blocks extends a run of A₀. Before
that step there is only one C₀ in a middle word. For a dominant u,
the C₀ letters are isolated in all cases. This rules out growing runs
of E in the one regime that needs the bound.

## Analyticity and Fourier estimates

At x=0 a D resets the ratio regardless of the initial positive ratio.
At z=0 every one-letter map resets it. These arguments are compatible
at the double-zero corner. Full blocks of bounded length form a finite
family, so their finitely many constant outputs admit a common union
of disks around them and 1. One can first shrink the disks to keep
every block denominator and terminal scalar in the right half-plane,
then shrink the parameter polydisk so the full block outputs stay
inside the disks. This order avoids any accumulation of errors across
the word. The sum of the scalar logs gives the required O(n) bound
on a fixed complex neighborhood.

In the small-x phase estimate the final D is essential. Its second
column is divisible by x. Thus for either ending state the whole
entry is at most a uniform constant times y, even for y=x. At the
interior D the first state was reached using J, so the three stated
paths really do contribute y, yx and yz. For the normalized entry Z,
one can also use

    1−|Z|² = ∑_{r<s} p_r p_s |w_r−w_s|²

for the individual path probabilities and phases. The two pairs
involving the reference path give a uniform positive multiple of
xθ₁²+zθ₂². The same argument applies to the indicated three paths
when x stays positive. Disjoint blocks occur with positive density
in both cases. This verifies (9) even when x and z vanish at different
rates.

## Limiting cases and quantifiers

For bounded S_j, integrality and positivity leave finitely many choices
of m_j. For unbounded S_j one may pass to divergence. In the latter
coordinates (9) bounds the normalized covariance away from singularity
by expansion at the origin. In the former coordinates the entire Fourier
arc corresponds to an O(1/n) displacement of the parameter, so Taylor
expansion is legitimate even at angles ±π. Mixed quadratic terms
involving one such displacement are O(n^{-1/2}) or smaller. For the
diverging scales the linear third-order angular remainders are
O(1/√S_j), without any comparable-growth hypothesis on the two scales.

When both scales are bounded, the Gaussian factor is empty and the
nonzero projected step produces a strict Poisson average gap. If one
scale is bounded the same reasoning applies whenever that coordinate
moves. Otherwise the extra division by B_n is needed. In this case
and when both scales diverge, the normalized step has unit length,
the extra weight is bounded by ‖t‖²/2, and its limiting Gaussian
integral is positive. The Poisson factor at a stationary coordinate
integrates to its strictly positive mass at the mean. This integral
argument avoids needing a local limit error smaller than B_n.

For a fixed ε, failure of a uniform threshold would provide a sequence
of violations with degrees tending to infinity. Only finitely many
directions and state orderings occur. Every further extraction above
still consists of violations, so constants valid only on the chosen
subsequence suffice for contradiction. The proof allows no inference
for a varying ε tending to zero, and the finite exact search supplies
no bridge to that missing region.

# Independent review of the Markov 6.3 estimates

I found no substantive gap in the paper proof in
`independent/bulk.md` (reviewed SHA-256
`94054664492e0f2614660454261f8f9ba834b056742c16439286ab0e36b846f7`).
The revised finite test (1) explicitly retains \(k\in D\cap\mathbb Z^2\),
and the revised initial entries agree with the pinned recurrence.

## Correspondence with the pinned Lean proposition

I checked `MathGKM/Markov.lean` at SHA-256
`8b8408e5cae9822fe0969afd4a70b408d48e69f750dffb88c253dba8ef167dbe`.
The initial upper-right entries of \(A_0,A_0^2 C_0,A_0 C_0\) are
\(1,(u+v)^2+u,u+v\). Their determinants are \(v,uv^2,uv\), and
their traces equal the corresponding entries times \(1+u+v\).
Cayley–Hamilton gives exactly the false and true branches of
`advance` from \(L^2R\) and \(LR^2\), respectively. Equation (2)
therefore counts the raw outer \(u\) and inner \(v\) exponents for
every generated middle label.

The integer points of \(D\) match `InPolygon` for these labels.
The three `WeakLC` clauses have centers \((i+1,j),(i,j+1),(i+1,j+1)\)
and steps \((1,0),(0,1),(1,-1)\), respectively. The argument proves
strict inequalities for eligible centers, including zero endpoint
coefficients. The separate initial endpoint labels have no valid triples.

## Checks on the estimates

- The four vertex contributions suffice for coercivity without assuming
  full support. The three selected paths in every length-three block
  supply independent coordinate phase differences. The row sum bound
  and \(\lfloor(n-1)/3\rfloor\ge n/6\) give (3).
- Differentiating both log ratios gives the displayed reciprocals.
  On the proposed strip all expanded terms stay within angle \(1/4\).
  The contraction implies \(12|s|/\sqrt q\le 3/32<1/8\), closing
  the induction. Centering cancels the linear term, and the Cauchy
  remainder bounds the phase by \(1/4\).
- The inner disk contribution is at least \(\|d\|^2/(32768\pi n^4)\).
  Condition (1) beats the absolute tail bound for every nonzero
  integer step under consideration. The tilt factors cancel exactly.
  The area and perimeter estimates justify the uniform proportion of
  triples outside the covered region.

## Extension to the other three sides

I also checked `independent/lower-edge.md` at
`5c8ec01b17273c07cfdd141f50f1021ef33547bd25c23d75ab90f3676898b079`
and `independent/strip.md` at
`8a607722e882e1adfeed3ea5b8fc2c8d42cce50881920a42d59217fe5c144d50`.
I found no substantive gap in either extension.

- Homogenizing the transfer makes each third count \(n-i-j\).
  The three zero-count faces reduce to binomial coefficients, and
  dropping the dominant coordinate sends every required step to a
  nonzero vector in \(\{0,\pm1\}^2\).
- In the small-\(x\) case with \(v\) dominant and \(i<a\), the two
  vertex bound is minimized at \(s=b/a\) since the slopes on either
  side are \(i-a\) and \(i\). Together with the \(i\ge a\) estimate,
  this controls \(L(1+\log^+z)\), crucial when \(z\) grows with \(n\).
  At \(x=0\) any full block containing \(D\) has zero second column.
  The radius \(K^{-6}\) keeps the ratio disk invariant and the scalar
  logs holomorphic. The last \(D\) in a decay block preserves the common
  ending weight in the comparison of selected paths to the whole entry.
- The mixed Gaussian and Poisson argument uses integer tilted means.
  The covariance lower bound follows by expanding the Fourier bound
  at zero. After the rescaling in (14), the error integrated against
  the normalized cosine factor on the central disk is
  \(O(n^{-c/3+4c/100})\), smaller than \(O(n^{-c/4})\).
  The tails decay faster than any inverse power. The central Poisson
  mass and the normalized Gaussian difference in (15) lose only
  subpolynomial factors, so the error cannot reverse the sign.

## Entropy estimate and arbitrary directions

I checked `independent/entropy.md` at
`70cf39c69356e29a2f27e2bbeee8e57a5fbfba43ff60e052bb4318e3beb0eac2`.
I found no substantive gap. The result allows a single absolute \(C\)
for **all** nonzero \(d\in\mathbb Z^2\), even along sequences of
directions whose lengths grow with \(n\).

- The determinant-one recursion gives both prefix formulas and the
  permutation of residues. Direct multiplication gives the displayed
  conjugated matrices. Their product has trace
  \(t^{-ab/m}(1+u+v)P(u,v)\). The two upper, two lower and two
  diagonal-increment sums are each at most \(1+m/s\), yielding (16).
- The bound \(j\ge\epsilon nb/(2a)\) in (17) is needed only in the
  branch with \(v\) dominant. With \(u\) dominant, \(L\le2\) suffices.
  For blocks with at most three \(D\)'s, at most four runs of \(E\)
  occur. The geometric sums bound their row norms by the stated \(K\).
  The perturbation estimate follows from
  \(K(e^{6LK^{-7}}-1)\le12LK^{-6}\le K^{-3}\).
  Grouping three full blocks gives the required interior and final
  \(D\)'s without an exponential loss in \(L\).
- Both shift maps have determinant \(\pm1\). For \(d_P\ne0\) a positive
  integer shift in at least one of the two Poisson terms loses at
  least the one-step fraction. For \(d_P=0\), taking
  \(B=\min(1,\|v\|^2)\) bounds the cosine weight by \(2+\|t\|^2\)
  regardless of the shift. The Gaussian difference divided by \(B\)
  is at least \(n^{-o(1)}\) even when \(v\) grows. These bounds make
  the error estimate uniform in \(d\). On a zero-count face, an
  arbitrary shift either leaves the support at one end or reduces
  to a binomial comparison with integral spacing.

The strongest reviewed argument confines possible failures to
\(\delta(k)\le Cn/(\log n)^2\), where \(\delta\) measures distance to
the lower supporting line. The projection rectangle bounds the number
of centers here by \(O(n^2/(\log n)^2)\). The resulting **proportion**
\(O(1/(\log n)^2)\) applies to each of the three fixed root directions.
The denominator estimate for valid triples need not hold uniformly for
arbitrarily long steps.

The constant is unspecified, and the remaining strip has unbounded width.

## Exact diagonal comparisons in the first layer

I checked `independent/first-layer.md` at
`57d7ab1f9d1d97e74956a1ad122b068dc3a26e2b1a5cc93db0804b75db833f2f`
and `independent/complement.md` at
`dff0cc9731e5c9ad8f21334dd47b6e63806bea9be91f6b030144b3da64df13cf`.
I corrected one intermediate identity in the first note. The slack is
\(D=bs-gj\), giving both \(s\ge1\) when \(D>0\) and \(D\equiv as\bmod g\).
I found no remaining substantive gap.

- Modulo \(T^a\) the prefactor of the weighted numerator is 1, and
  each positive exponent below \(a\) selects at most one lattice
  point. The two zero-exponent vertices contribute separately.
  In the first shear grouping, a noncommuting pair has \(0<e+f<a\).
  Its destination residues cannot differ by \(0\) or \(\pm a\bmod m\),
  so the one-site arcs are disjoint. In the second grouping the relative
  displacement is less than \(1/g\). At a shared destination the upper
  shear precedes the lower one, including at the cyclic cut up to rotation.
  The relation \(d-ay=-cg\) follows from \(d=ap-cm,\ y=p-2c\).
- In the trace expansion a subset of size \(s'\) contributes \(s'-k\)
  first-state stays and \(2k\) changes. These give exactly the denominator
  power \(2s'\) and numerator in (19). Coprimality selects the cardinality
  from the residue, with the stated separate treatment at \(D=0\).
  The step \((1,-1)\) preserves \(s\) and increments \(D\) by \(g\).
- For two missing sites the bracket equals \((1-q)^2J+4qK\).
  Expanding gives the stated coefficients and log-concavity comparisons.
  Under complementation \(E+E'=2gk\) and the two remainders sum to \(g\)
  for \(0<s<g\). The reversal factor is therefore \(q^{2s-1}\), giving
  the stated \(q^{3-e}\) in \(H_2\). The two binomial ratios in the
  strict range give the normalized gap
  \(p(\mathbb E X\,\mathbb E Y-(p-1)\operatorname{Cov}(X,Y))\),
  positive by the stated range bound.
- As a finite cross-check, I evaluated the two bivariate recurrence
  branches with integer arithmetic for all 307 middle labels with
  \(b\le31\). I evaluated (19) independently by counting subsets by
  cardinality, transitions and wraps, tracking the first and last
  states to close the cycle. All 3,572 first-layer values, including
  the separate vertices, matched. All 1,059 diagonal triples satisfying
  (18) in that sample passed the weak inequality.

These paper arguments cover all diagonal triples satisfying (18) when
\(1\le b-a\le5\), and the specified lines and strict range for larger gaps.

## Exhaustive calculation for gaps through 48

I checked `independent/gaps.md` at
`59ec04da9ca26ad131a291edeb4148902fea47dc71f694cefa41ec9d877dad13`
and `experimental/gap_certificate.py` at
`1f501dace410bb01d16236bae2ee43e710db9305eda4b4f86b2b8082c515a757`.

- Each transition from first to second contributes \(4q\), each
  first-state stay contributes \((1+q)^2\), and second-state sites give
  \(q^{R-w(P)}\) collectively. Thus the common shift from (19) is
  \(R-\lfloor sR/g\rfloor\). The two starting states in the code each
  contribute their matching final component to the trace.
- For a fixed \(s\), the sum of the nonnegative digits before packing
  is \(\binom gs4^s<2^{3g+1}\). Consequently the integer calculation
  recovers every coefficient without carries. The shift, degree,
  coefficient sum and interval support checks accompany all \(2s-1\)
  adjacent comparisons, and optimized execution is rejected.
- I reran the checker and independently counted 712 coprime residue pairs
  including \((1,0)\), 22,963 polynomials and 833,273 comparisons.
  Directly enumerating binary cycles and their original off-diagonal
  exponents reproduced every coefficient of all 375 polynomials for
  \(g\le12\).

The calculation and the convolution proof imply the weak inequality for
every diagonal triple satisfying (18) with \(1\le b-a\le48\), with no
bound on \(a+b\). They do not cover higher layers or the other directions.

## Two residue classes and the linear bound

I checked `independent/one-wrap.md` at
`a4526b197580c5887d16213740b0b2a01400c2a760a3926172494bd4cdc871d6`
and `independent/linear-range.md` at
`f44d319b82c7a0d618cd7e293ec144283f20304d33011ad712ba6f1fc9ba72b4`.
I found no substantive gap in either paper argument.

- Marking a run start counts every cyclic configuration exactly \(k\)
  times, even for periodic configurations. Rotation gives the fraction
  \(s/g\) for the exceptional site. For \(R=g-1\) the floor term is
  \(s-1\), so the two coefficients of \(L\) exchange places. The
  product rule gives the displayed derivative identity. The endpoint
  multiplicities \(1,v-u\) leave \(u-1\) roots in \((0,1)\), including
  the empty case \(u=1\). The transformed quadratics have two negative
  roots each. This proves the weak comparisons throughout (18) for
  \(R=\pm1\bmod g\), without a bound on \(g\).
- For the subset chain, a distance-two step requires distinct insertions
  at shared available sites. On the side with larger total insertion
  weight, only neighbors of its unique extra site can contribute positive
  shared residual mass. The bound \(2\alpha(\alpha-1)/q\le32/135\)
  gives the claimed contraction. When \(u=1\) both reduced sets are
  empty. Reversibility and the Lipschitz bound give variance at most
  \(3u/2\) for the conditional mean. The conditional binomial adds
  at most \(s/2\).
- Matching the mean gives a signed difference nonnegative between its
  first and last positive sites, even with gaps in the common support.
  The quadratic test thus bounds the variance under the coefficient
  weights. The covariance ratio is at most \(2/3\) for \(l\ge5s\),
  proving strict comparisons there for every gap and residue in (18).
- For all gaps through 12, exact integer and rational checks matched
  the run formula for 131 nonconstant-state cases, checked (20) at
  \(q=3/5,7/10,4/5,9/10,1\) for all 375 numerators, and confirmed
  strict comparisons at \(l=5s\) for each of their series.

The full conjecture remains open here. This review compares the arguments
with the supplied Lean statement. It provides neither a kernel-checked
proof nor an independent audit of the original publication.

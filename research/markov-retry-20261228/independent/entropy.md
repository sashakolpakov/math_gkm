# A sharper strip by conjugation at the lower normal

This paper proof, unverified in Lean, sharpens [strip.md](strip.md).
It uses the transfer in [bulk.md](bulk.md), the tilt coordinates in
[lower-edge.md](lower-edge.md) and the Fourier comparison in [strip.md](strip.md).

**Theorem.** An absolute \(C>0\) exists such that, for every generated middle
label, with \(n=a+b-1\) and \(k=(i,j)\in D\cap\mathbb Z^2\),
\[
 \delta(k)=\frac{bi+aj-ab}{\sqrt{a^2+b^2}}>\frac{Cn}{(\log n)^2}
 \quad\Longrightarrow\quad
 A(k)>0,\quad A(k)^2>A(k-d)A(k+d)\quad(0\ne d\in\mathbb Z^2).
\]
As before, coefficients with negative coordinates are zero. For the
horizontal, vertical and constant-sum triples of the pinned root the center
is respectively \((i+1,j),(i,j+1),(i+1,j+1)\) in its indexing, and the
step is \((1,0),(0,1),(1,-1)\). In particular
the proportion of triples left unresolved in each required direction is
\(O(1/(\log n)^2)\). Indeed, \(\delta\) measures distance to the full
supporting line. The orthogonal projection of \(D\subseteq[0,n]^2\)
onto that line has length at most \(\sqrt2 n\). Therefore the strip in
\(D\) lies inside a rectangle of this length and width \(Cn/(\log n)^2\).
Putting a unit square around each lattice point increases the two dimensions
by at most \(\sqrt2\) each. The total number of triples per direction is
\(\Omega(n^2)\) by the area and lattice count in [bulk.md](bulk.md).
The constant is nonexplicit, and this is a partial result.

## A source-specific bound on the tilted entropy

Use the full word \(A_0,C_0\) before peeling its ends, in the order
of [bulk.md](bulk.md). Put \(m=a+b\). For each prefix of length \(j\),
let \(c_j\) be its number of \(C_0\)'s and set
\[
 D_j=aj-mc_j,\qquad h_j=D_j/m.
\]
We have \(0\le D_j<m\). This follows directly by induction from ordered
concatenation. It holds for the two initial endpoints. If the parent
words have indices \(a_l,b_l\) and lengths \(m_l\) for \(l=1,2\), then
\(a_2m_1-a_1m_2=1\) initially and this determinant persists on replacing
either endpoint by the sum. For a prefix inside the first word,
\(D_j=(mD^{(1)}_j+j)/m_1\), which is nonnegative and at most
\(m+1-m/m_1<m\). For a prefix of length \(m_1+r\) one has
\(D_{m_1+r}=1+(mD^{(2)}_r-r)/m_2\), likewise in \([0,m)\).
Since \(\gcd(a,m)=1\) by the determinant, \(h_0,\ldots,h_{m-1}\)
permute \(0,1/m,\ldots,(m-1)/m\). With \(\alpha=a/m,\ \beta=b/m\),
the next letter is \(A_0\) for \(h_j<\beta\) and \(C_0\) otherwise.

Fix \(s>0\), \(t=e^{-s}\), \(u=t^\beta\), \(v=t^\alpha\).
Conjugate the full word as in (2), so the two transfers are
\[
 T_A=\begin{pmatrix}v&u\\v&u+1\end{pmatrix},\qquad
 T_C=\begin{pmatrix}v+1&u\\v&u\end{pmatrix}.
\]
Use the diagonal matrices
\[
 B_j=\operatorname{diag}
       (t^{\alpha(j-c_j)-\beta},t^{\beta c_j}).
\]
The transfer at position \(j+1\), changed to \(B_j T B_{j+1}^{-1}\),
is respectively
\[
 \begin{pmatrix}1&t^{h_j}\\t^{\beta-h_j}&1+t^\beta\end{pmatrix}
 \quad\text{or}\quad
 \begin{pmatrix}1+t^\alpha&t^{h_j-\beta}\\t^{1-h_j}&1\end{pmatrix}.
\]
All exponents in these two cases are nonnegative. Since
\(B_m=t^{ab/m}B_0\), the trace of the product of the changed transfers is
\[
 t^{-ab/m}(1+u+v)P(u,v).
\]
This uses the full-word trace identity proved in [bulk.md](bulk.md).

To bound the trace, use twice the product of maximum row sums. Each row
sum is at most 1 plus the sum of both off-diagonal entries and the diagonal
increment. Across the word, the upper off-diagonal exponents are the two
lists \(0,1/m,\ldots,(b-1)/m\) and \(0,1/m,\ldots,(a-1)/m\).
The lower off-diagonal lists are those lists increased by \(1/m\), and
each diagonal increment is bounded by the corresponding lower off-diagonal
entry. Using \(\sum_{r\ge0}e^{-sr/m}\le1+m/s\) gives the exact estimate
\[
 \log P(t^\beta,t^\alpha)+s ab/m \le \log2+6(1+m/s).
\]
Consequently the minimum tilt objective \(f\) of (6) satisfies
\[
 f\le\log 2+6(1+m/s)+s\,(bi+aj-ab)/m
   \le\log2+6(1+m/s)+s\delta(k).                               \tag{16}
\]
This also bounds individual coefficients by \(\log A(k)\le f\) whenever
\(A(k)>0\). To see the entropy interpretation, regard every monomial
contribution from (2) as a separate path. Under the tilt of mean \(k\),
a path of exponent \(l\) has probability \(e^{t'\cdot l}/P(e^{t'_1},e^{t'_2})\)
where \(t'\) minimizes the objective. The expected negative log probability
is exactly \(f\).

## Improved scales and run lengths

Argue by contradiction as in [strip.md](strip.md), now with a sequence
of exceptional centers and possibly varying nonzero integral directions
satisfying \(\epsilon=\delta(k)/n\) and
\(\sqrt\epsilon\log n\to\infty\). Boundary faces follow directly from
their binomial formulas, also for arbitrary integral \(d\). Indeed, either
one endpoint has a negative homogeneous count, or both lie on the same
face line where strict binomial log-concavity extends to any spacing.
Thus assume positive counts and tilt as in (6)–(8).

Choosing \(s=1/\sqrt\epsilon\) in (16) gives \(f=O(n\sqrt\epsilon)\).
The argument of (7) now gives
\(\log^+z=O(1/\sqrt\epsilon)=o(\log n)\).
As in [strip.md](strip.md), take limits of \(\log x/\log n\) and
\(\log z/\log n\) along a subsequence. If both are zero, the proof in
[bulk.md](bulk.md) already gives the conclusion for every \(d\).
If \(x=n^{o(1)}\) and \(z\le n^{-c_0}\) for some fixed \(c_0>0\),
the one-letter proof of the analytic estimates and (13) in
[strip.md](strip.md) applies unchanged.

In the remaining case \(x\le n^{-c_0}\), the same calculation preceding
(12) with \(f\) in place of \(n\log 3\) gives
\[
 L=O(1/\epsilon)=o((\log n)^2),\qquad
 L\log^+z=O(1/\sqrt\epsilon)=o(\log n),                         \tag{17}
\]
where \(L\) is one plus the maximum run of \(E\)'s. For clarity, if the
first state is \(u\), then \(L\le2\). If the first state is \(v\), the
bound on \(i-a\) becomes
\[
 i-a\le f/\log(1/x)=O(n\sqrt\epsilon/\log n)=o(\epsilon n)
 \quad\text{when }i\ge a.
\]
Thus \(j\ge\epsilon nb/(2a)\) in every case and \(b/a\le2/\epsilon\).
For \(z>1\) and \(i\ge a\), use \(f\ge j\log z\). For \(z>1\) and
\(i<a\), the minimum over the tilt ratio in (7) occurs at \(b/a\),
since the left branch has slope \(i-a<0\). Hence
\(f\ge((b/a)i+j-b)\log z\ge\epsilon n(b/a)\log z\).
The source bound \(L\le2+b/a\) proves (17).

## Avoiding exponential losses in the run length

The earlier bound \((4+z)^{L+2}\) need no longer be subpolynomial.
Instead split the core into consecutive blocks \(E^rD\) with \(r<L\)
and a final tail \(E^r\) of length less than \(L\). Work first at
\((0,z)\) in (8). For \(l\ge1\),
\[
 T_E^l=\begin{pmatrix}1&0\\1+z+\cdots+z^{l-1}& z^l\end{pmatrix},
 \qquad T_D=\begin{pmatrix}1+z&0\\1&0\end{pmatrix}.
\]
Thus any word of length at most \(3L\) with at most three \(D\)'s,
including every subword, has maximum absolute row sum at most
\[
 K=32L(3L+1)^4(2+z)^3\max(1,z)^{3L}=n^{o(1)}.
\]
The row-sum norm is submultiplicative. If the two variables change by at
most \(\rho=K^{-8}\) in modulus, each transfer changes by at most
\(2\rho\) in this norm. Expanding the perturbed product over the set
of changed positions, the norm of the difference is at most
\[
 K\big((1+2K\rho)^{3L}-1\big)\le K^{-3}.
\]
Indeed every term with \(h\) changes has at most \(h+1\) unchanged
subwords, and the final inequality follows from \(K\ge32L\).

At the unperturbed parameters each block \(E^rD\) sends \((1,R)^t\) to a
column independent of \(R\), with first component at least 1 and both
components bounded by \(K\). The tail applied to \(\mathbf1\) has the
same bounds. For \(|R|\le4K\), each component changes under perturbation
by at most \(4K^{-2}<1/4\). Therefore the ratios stay in \(|R|\le 4K\)
and the scalar first components stay in the right half-plane, of real
part at least \(3/4\) and modulus at most \(2K\). The boundary row
\((1,x')\) gives the last scalar \(1+x'R\) with \(|x'|\le\rho\).
Summing their logs gives an analytic log of modulus \(O(n\log K)\).
Since \(x=o(\rho)\), Cauchy's estimate gives the asserted derivative
bounds \(n^{1+o(1)}\) through order three on a polydisk of subpolynomial
radius around \((x,z)\).

For (13) group the full blocks in threes. Each group has length at most
\(3L\), ends in \(D\), and has a strictly interior \(D\). There are
at least \(n/(5L)\) groups eventually. Every entry contains the selected
terms \(y,yx,yz\) as in (9), with \(y\in\{1,x\}\) the ending weight.
At the actual weights the entry is at most \(2Ky\). For \(y=1\) this is
the perturbed matrix bound, and for \(y=x\) use the prefix bound and the
last column \((x,x)^t\) of \(T_D\). The weighted triangle estimate from
(9) proves (13), since \(K,L,1+x+z\) are subpolynomial. This supplies
both estimates needed for (14).

## Allowing any integral direction

Equation (14) of [strip.md](strip.md) now follows unchanged. It is
independent of \(d\). For arbitrary nonzero integral directions, possibly
varying with the sequence, the two exponent coordinates in (8) change by
\((d_1,-d_1-d_2)\) or \((d_2,-d_1-d_2)\). Each coordinate transformation
is unimodular, so the new shift is still integral and nonzero. Denote this
shift by \(d\) in (15).
Use \(B=1\) when \(d_P\ne0\) and
\(B=\min(1,\|v\|^2)\) otherwise, where \(v_j=d_j/\sqrt{S_j}\) on \(F\).
Then \(W\le2+\|t\|^2\) as before, so the error estimate and (15)
remain valid uniformly in the shift. At an integral Poisson mean, a shift
by any positive integer loses at least the fraction \(1/(m_j+1)\), and
no shift increases mass. A shift outside the support has zero mass.
Thus the case \(d_P\ne0\) is unchanged. Otherwise put
\(s=v^tQ^{-1}v/2\). The bound \(s\ge B n^{-o(1)}\) suffices since
\(1-e^{-s}\ge\tfrac12\min(1,s)\). The replacement integral still
dominates the error. This proves the same strict arithmetic mean comparison
and the theorem.

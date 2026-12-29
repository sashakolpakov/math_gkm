# A quantitative exception strip along the lower side alone

This paper argument sharpens [lower-edge.md](lower-edge.md) using the
transfer and tilt in [bulk.md](bulk.md). It is unverified in Lean.

**Theorem.** There is an absolute constant \(C\) such that, for every
generated middle label of degree \(n=a+b-1\), the literal coefficient is
positive and strictly log-concave in all three required directions at every
center \((i,j)\in D\cap\mathbb Z^2\) with
\[
 \frac{bi+aj-ab}{\sqrt{a^2+b^2}} > C\frac{n}{\log n}.
\]
This includes centers arbitrarily close to, or on, the other three sides.
It does not provide a numerical \(C\) or settle all triples in the strip.

## Reduction and the role of the source word

If no such \(C\) exists, there are exceptional centers along a sequence with
\(n\to\infty\) and
\[
 \epsilon=\delta(k)/n,\qquad \epsilon\log n\longrightarrow\infty .
\]
Indeed \(n\ge 2\) and each bounded degree supplies finitely many labels and
centers. Use (5)–(8) of [lower-edge.md](lower-edge.md), with this variable
\(\epsilon\). The binomial faces are already settled. Keep the same ordering
of states and direction \(d\) along a subsequence. Write \(\lambda=(x,z)\)
as in (8), so \(x\le1\) and
\[
 z\le \exp(\log(3)/\epsilon)=n^{o(1)}
\]
by (7). Here and below \(r_n=n^{o(1)}\) for positive \(r_n\) means
\(|\log r_n|=o(\log n)\). Bounds written with \(\le n^{o(1)}\) are
one-sided. Take subsequences so that \(\log\lambda_j/\log n\) have limits
in \([-\infty,0]\).

If both limits are zero, the ratio \(q\) in the quantitative interior
argument is \(n^{o(1)}\). That proof from (3) onward applies, since
\(n^{1/3}q^4\) dominates \(\log n\). Otherwise some coordinate is
\(\le n^{-c_0}\) for a fixed \(c_0>0\).

Suppose first \(x\le n^{-c_0}\). Let \(L\) be one more than the maximum
run length of \(E\) in (8). We claim
\[
 L(1+\log^+ z)=o(\log n),\quad \log^+ z=\max(0,\log z).        \tag{12}
\]
When the first state is \(u\), \(L\le2\) by the source word. When it
is \(v\), \(x=u/v\) and \(z=1/v\). If \(z<1\), the pure first state
gives \(i\log(1/x)\le n\log3\) by (6). For \(z\ge1\) and \(i\ge a\),
the vertex \((a,0)\) gives
\[
 (i-a)\log(1/x)+(i+j-a)\log z\le n\log3.
\]
In every case \(i-a\le O(n/\log n)=o(\epsilon n)\). The lower slack gives
\[
 j\ge \frac ba (\epsilon n-(i-a))
   \ge \tfrac12\epsilon n\, b/a
\]
eventually. Thus \(b/a\le 2/\epsilon\), and the source run bound in
[lower-edge.md](lower-edge.md) gives \(L\le 2+b/a=o(\log n)\).
For \(z\ge1\) and \(i\ge a\), the vertex inequality just displayed gives
\((b/a)\log z\le 2\log(3)/\epsilon\). For \(z\ge1\) and \(i<a\),
the minimum over \(s\ge1\) in (7) occurs at \(b/a\) since the first
branch has slope \(i-a<0\). Hence
\[
 n\log 3\ge ((b/a)i+j-b)\log z
           \ge (b/a)\epsilon n\log z.
\]
This also holds trivially when \(z=1\). These estimates prove (12).

## Analytic and Fourier bounds with subpolynomial losses

We will use that the real logarithm \(H_n=\log G_n\) has a holomorphic
extension on a polydisk about \(\lambda\) of radius \(n^{o(1)}\), with
all derivatives through order three bounded by \(n^{1+o(1)}\) on half
that polydisk. We also need the centered characteristic function bound
\[
 |\phi_n(\theta)|\le
 \exp\left(-c_n\sum_{j=1}^2 S_j\theta_j^2\right),
 \qquad S_j=n\lambda_j,\quad c_n=n^{o(1)}>0,                  \tag{13}
\]
throughout the Fourier torus.

When \(x\le n^{-c_0}\), use full blocks of length \(L\), leaving a short
block on the left. Put \(K=(4+z)^{L+2}\), which is \(n^{o(1)}\) by (12).
At \((0,z)\) a full block maps \((1,r)^t\) to a column independent of
\(r\) because its second column vanishes. Its first component is at least
1, and both components are bounded by \(K\). The same estimates hold for
the scalar from the boundary row times the short block, since the row
specializes to \((1,0)\). Throughout the complex unit polydisk about
\((0,z)\) all matrix entries of these products and boundary products are
bounded by \(K\) by row sums. Cauchy's estimate on the half polydisk
bounds each partial derivative by \(2K\). Hence on the polydisk of radius
\(K^{-6}\), for \(|r|\le 4K\) each component changes from its value at
\((0,z)\) by at most \(4K(1+4K)K^{-6}<1/4\). Consequently the ratio
remains of modulus at most \(4K\), while the scalar first component
remains in the right half-plane with real part at least \(3/4\) and
modulus at most \(2K\). The same scalar bounds hold for the boundary.
Summing principal logs as in the previous proof gives an analytic log
bounded by \(O(n\log K)\). Since \(x=o(K^{-6})\), a further application
of Cauchy's estimate proves the required derivative bounds.

For (13), take disjoint groups of length \(2L+1\) and the subblocks
ending with \(D\) and containing an interior \(D\), as in the proof of
(9). If \(y\in\{1,x\}\) is the ending weight, the selected terms are
\(y,yx,yz\). Each entry is at most \(y(4+z)^{2L+1}\), using the final
column of \(T_D\). The selected normalized masses therefore exceed a
common factor \(n^{o(1)}\) times \(1,x,z\), respectively. The loss in
the weighted triangle inequality is at most a constant times
\(1+x+z\le n^{o(1)}\). There are at least \(n/(5L+5)\) groups eventually.
This proves (13).

In the remaining case \(x=n^{o(1)}\) and \(z\le n^{-c_0}\), use one-letter
ratio maps at \(z=0\). For \(x\in[0,1]\) they send the fixed disk
\(|r-1|\le 1/4\) to 1 and the scalar factors have real part at least 1.
By compactness the disk is invariant on a fixed complex neighborhood
of these parameters, with scalar factors bounded and separated from the
imaginary axis. This gives the stated analytic bounds. For (13), use the
triples in the first case of (9). The common selected mass factor includes
at worst \(x^2=n^{o(1)}\), and all entries are bounded above, as required.

## Separating scales

By (10) of [lower-edge.md](lower-edge.md), the positive integer tilted means
satisfy \(1\le m_j\le S_j n^{o(1)}\). Thus the limits of
\(\log S_j/\log n\) belong to \([0,1]\). Partition the indices into
\(P\), with limit zero, and \(F\), with positive limit. On \(P\) we have
\(S_j=n^{o(1)}\) and \(1\le m_j\le n^{o(1)}\). On \(F\) choose a fixed
\(0<c\le1\) such that \(S_j\ge n^c\) eventually. Set \(c=1\) if \(F\)
is empty. Write
\[
 Q=(V_{jk}/\sqrt{S_j S_k})_{j,k\in F},
\]
where \(V\) is the tilted covariance. All eigenvalues of \(Q\) are
\(n^{o(1)}\), since (13) gives \(Q\ge2c_n I\) at second order at the
origin and (10) bounds every entry by \(n^{o(1)}\).

Use variables \(\eta_j=\theta_j\) on \(P\) and \(t_j=\sqrt{S_j}\theta_j\)
on \(F\). With \(\kappa=c/100\), uniformly for \(\|t\|\le n^\kappa\)
and all \(\eta\), we have
\[
 \phi_n(\theta)=
 \Psi_n(t,\eta)+O(n^{-c/3}),\qquad
 \Psi_n=e^{-t^tQt/2}
    \prod_{j\in P}\exp\{m_j(e^{i\eta_j}-1-i\eta_j)\}.          \tag{14}
\]
Indeed use the Taylor expansion from (11), keeping the actual \(Q,m\).
The increments \(\Delta_j=\lambda_j(e^{i\theta_j}-1)\) have modulus
at most \(n^{-1+o(1)}\) on \(P\) and \(n^{-1/2+\kappa+o(1)}\) on \(F\).
These increments lie inside the analytic polydisk. The third-order error
and all quadratic terms touching \(P\) are bounded by
\(n^{-1/2+3\kappa+o(1)}\). On \(F\), replacing \(\Delta_j\) by
\(i\lambda_j\theta_j\) in the quadratic terms costs the same bound, since
each replaced increment changes by at most \(O(n^{-1+2\kappa})\).
The centered linear terms on \(F\) give the remaining quadratic terms
with error bounded by a constant times
\(\sum_{j\in F}m_j |\theta_j|^3\le n^{-c/2+3\kappa+o(1)}\).
On \(P\) the centered linear terms give the Poisson exponents exactly.
Exponentiation gives (14), since \(|\Psi_n|\le1\).

## Comparing the gap with the error

Let \(v_j=d_j/\sqrt{S_j}\) on \(F\). Set \(B=1\) if \(d_P\ne0\), and
\(B=\|v\|^2\) otherwise. Multiply the central tilted probability minus the
average of its two neighbors by \(\prod_{j\in F}\sqrt{S_j}/B\).
Fourier inversion gives the integral of \(\Re\phi_n\) against
\[
 W(t,\eta)=\frac{1-\cos(v\cdot t+d_P\cdot\eta)}B
 \quad\text{with measure}\quad (2\pi)^{-2}dt\,d\eta .
\]
In both cases \(0\le W\le2+\|t\|^2\). Replace \(\phi_n\) by \(\Psi_n\)
and extend the integral in \(t\) to the whole Euclidean space. The total
error is \(O(n^{-c/4})\). In fact the central part costs at most
\(O(n^{-c/3+4\kappa})\) by (14), and both tails decay faster than every
inverse power of \(n\) by (13) and \(Q\ge2c_n I\). The central region fits
in the original integration domain since \(S_j\ge n^c\) on \(F\).

Write \(p\) for the joint probability mass of independent Poisson variables
of means \(m_P\). The replacement integral is exactly
\[
 \frac{(2\pi)^{-|F|/2}}{\sqrt{\det Q}}\,
 \frac{p(m_P)}{B}
 \left(1-e^{-v^t Q^{-1}v/2}
   \frac{p(m_P+d_P)+p(m_P-d_P)}{2p(m_P)}\right).             \tag{15}
\]
Empty Gaussian or Poisson factors have value 1, and the empty quadratic
form has value zero. This follows by Fourier inversion for the Poisson
variables and the Gaussian integral, or by diagonalizing \(Q\) and using
the one-dimensional Gaussian transform.

The expression (15) is positive and at least \(n^{-o(1)}\). For each
Poisson coordinate of integer mean \(m\), its central mass is maximal
by the successive mass ratios. It is at least \(1/(4m+2)\), since at
least half the law lies in \([0,2m]\) by Markov's inequality. If
\(d_P\ne0\), one of the joint shifted masses loses at least the fraction
\(1/(m_j+1)\) at a coordinate with an upward step, and neither increases.
The parenthesis is then at least \(1/(2(m_j+1))\). If \(d_P=0\), the
quadratic form \(s=v^tQ^{-1}v/2\) is at least \(B n^{-o(1)}\) and tends
to zero, so \((1-e^{-s})/B\ge s/(2B)\ge n^{-o(1)}\) eventually. All
remaining factors are \(n^{o(1)}\) by the eigenvalue and mean bounds.

The polynomially smaller error therefore preserves strict positivity.
As in [bulk.md](bulk.md), the arithmetic mean comparison yields the
strict raw inequality by exact cancellation of the tilt factors. The
contradiction proves the claimed existence of \(C\).

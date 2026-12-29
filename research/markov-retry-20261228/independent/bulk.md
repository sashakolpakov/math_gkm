# Strict log-concavity in the interior, uniformly in the Farey path

This is a paper proof, without a Lean verification. It proves an asymptotic
partial result about the literal integer coefficients of the pinned root.
The boundary region left over is unbounded.

## Statement

Write \(n=a+b-1\) for the degree and
\(P(u,v)=\sum_{k} A(k) u^{k_1}v^{k_2}\) for the actual numerator at any
generated middle label. Write
\[
 D=\{(x,y)\in\mathbb R_{\ge0}^2:
 bx+ay\ge ab,\ x+y\le n\}.
\]
All distances below are Euclidean and logs are natural. There is an absolute
\(n_0\) such that whenever \(n\ge n_0\) and \(k\in D\cap\mathbb Z^2\)
satisfies
\[
 \operatorname{dist}(k,\partial D)\ge 21 n/\log n,
\]
then
\[
 A(k)^2>A(k-d)A(k+d)
 \qquad (0\ne d\in\mathbb Z^2).
\]
Indices outside the nonnegative quadrant are extended by zero. This includes
all three directions required in the question, simultaneously, with no
normalization. In particular the proportion of unresolved triples in each
direction is \(O(1/\log n)\), uniformly for *each* sufficiently large label,
including sequences of labels tending to either endpoint.

For a finite sufficient criterion one may take \(n\ge 6\), \(k\in D\cap\mathbb Z^2\),
and replace the distance requirement by the following test.
Put \(r=\operatorname{dist}(k,\partial D)>0\)
and \(q_0=\exp(-\sqrt{2}\,n\log(3)/r)\). It suffices that
\[
 \frac{n^{1/3} q_0^4}{324\pi^2\,256^2}
 > \log(65536\pi n^4).                                      \tag{1}
\]
This explicit estimate is conservative. The asymptotic claim is its main use.

## Positive transfer and the tilt

Here is the source bridge in ordinary algebra. For the endpoints \(0/1\) and
\(1/1\) use respectively the matrices \(A_0\) and \(A_0 C_0\), where
\[
 H=\begin{pmatrix}v&1\\uv&u\end{pmatrix},\quad
 A_0=H+E_{22},\quad C_0=H+E_{11}.
\]
For the middle take their ordered product. Replace the appropriate endpoint
by the product at every step. For each of the three matrices \(M\) the
upper-right entry is the numerator, the determinant is \(u^a v^b\), and
the trace is \((1+u+v)M_{12}\). These identities follow initially by
multiplication. In order the initial entries are \(1,(u+v)^2+u,u+v\)
and the traces are those entries times \(1+u+v\). They persist since
for endpoints \(L,R\) the next middle is
\(L^2R=(\operatorname{tr} L)LR-(\det L)R\) or
\(LR^2=(\operatorname{tr} R)LR-(\det R)L\). The corresponding entries give
the two pinned recurrence branches, and the trace condition is linear.
This recovers the bridge of `research/MarkovRawMatrix18.lean` and
`research/MarkovGasF80.lean`.

The word has \(b\) copies of \(A_0\) and \(a\) of \(C_0\), starts with
\(A_0\), and ends in \(C_0\). Peel off these two letters. Conjugation by
\(\operatorname{diag}(1,u)\) gives the polynomial identity
\[
 P=(v,u)\,T_1\cdots T_{n-1}\,\mathbf 1,\qquad
 T_j=J+E_{h_j h_j},\qquad
 J=\begin{pmatrix}v&u\\v&u\end{pmatrix},\quad
 \mathbf 1=(1,1)^t,                                         \tag{2}
\]
where \(h_j=2\) for \(A_0\) and \(1\) for \(C_0\). In particular the
coefficients are nonnegative, all exponents have norm at most \(n\), and
\(P(1,1)\le2\cdot3^{n-1}\le 3^n\). The four vertices of \(D\) occur as
exponents. Choosing all \(J\)'s gives \((u+v)^n\). Staying always in state
2 and choosing every available \(E_{22}\) gives \(u^a\), and the analogous
state 1 choice gives \(v^b\). This works also when two vertices coincide.

Minimize \(f(t)=\log P(e^{t_1},e^{t_2})-k\cdot t\) over real \(t\).
Vertex support and the ball of radius \(r\) in \(D\) give
\(f(t)\ge r\|t\|\). Thus a minimizer exists and at it
\(\|t\|\le n\log(3)/r\). Fix this minimizer and write
\[
 u=e^{t_1},\quad v=e^{t_2},\quad
 m=\min(1,u,v),\quad M=\max(1,u,v),\quad q=m/M\ge q_0.
\]
The bound uses \(\max(0,t_1,t_2)-\min(0,t_1,t_2)\le\sqrt2\|t\|\).
Under the probability law \(p(l)=A(l)e^{t\cdot l}/P(u,v)\), the exponent
\(X\) has mean \(k\), by differentiation. Let
\(\phi(\theta)=\mathbb E\exp(i\theta\cdot(X-k))\).

## Uniform decay on the Fourier torus

For \(\theta\in[-\pi,\pi]^2\) we claim
\[
 |\phi(\theta)|\le
 \exp\left(-n q^3\|\theta\|^2/(324\pi^2)\right).             \tag{3}
\]
Group the transfers of (2) into consecutive triples. Fix an entry of one
such block, hence a starting and ending state. Write \(x\) for the weight
of the state selected by the middle projector, \(y\) for the other weight,
and \(z\) for the weight of the ending state. The three terms
\(xz,x^2z,xyz\) occur. To get the first, use \(J\), the middle projector,
then \(J\). To get the others use three \(J\)'s. After division by the
positive real entry, each of these monomial contributions has mass at least
\(p_* = q^3/27\), since each weighs at least \(m^3\) and the row sum is
at most \((3M)^3\).

On replacing \((u,v)\) by \((ue^{i\theta_1},ve^{i\theta_2})\) the entry
ratio is a convex combination \(Z\) of phases. The three selected phases
are \(w,we^{i\theta_1},we^{i\theta_2}\) in some order. With \(\eta\) a unit
complex number in the direction of \(Z\) (arbitrary at zero),
\(1-|Z|\) is half the average squared distance to \(\eta\). By the squared
triangle inequality it is at least
\[
 \frac{p_*}{8}\sum_{j=1}^2|1-e^{i\theta_j}|^2
 \ge \frac{p_*}{2\pi^2}\|\theta\|^2 .
\]
Take absolute values entrywise and multiply the bounds using the positive
real matrices. There are at least \(n/6\) full triples for \(n\ge6\).
The ungrouped factors are bounded by their real analogues. This proves (3).

## Positive real part in a neighborhood of the origin

We prove
\[
 \Re\phi(\theta)\ge 0\quad\text{for}\quad
 \|\theta\|\le \rho=\frac{\sqrt q}{256 n^{1/3}}.              \tag{4}
\]
Fix a real unit vector \(h=(h_1,h_2)\) and put
\(U=u e^{s h_1}, V=v e^{s h_2}\) for complex \(|s|\le R=\sqrt q/128\).
Multiply (2) from the right, beginning with \(\mathbf1\). Represent a
partial column by a scalar times \((1,e^z)^t\), starting at \(z=0\).
For the two possible transfers the new log ratio is respectively
\[
 F_A=\log(V+(U+1)e^z)-\log(V+Ue^z),\qquad
 F_C=\log(V+Ue^z)-\log(V+1+Ue^z).
\]
The added log scalar is \(G=\log(V+Ue^z)\) or
\(\log(V+1+Ue^z)\). The boundary row contributes one last
\(\log(V+Ue^z)\). All these logs use the right half-plane.

On \(|\Im z|\le1/8\) each summand inside a log has argument of modulus
less than \(1/4\), so the log's partial derivatives in \(s,z\) have modulus
at most 2. In particular \(|\partial_s F|\le4\). We also have
\[
 |\partial_z F|\le (1+\sqrt q/2)^{-1}\le 1-\sqrt q/3.
\]
Indeed the reciprocals of the two \(z\)-derivatives are
\[
 1+2U+V e^{-z}+U(U+1)e^z/V,\qquad
 1+2V+V(V+1)e^{-z}/U+Ue^z .
\]
Upon expansion each nonconstant term has argument of modulus less than
\(1/4\). In the first expression the pair \(V e^{-z}, U e^z/V\) has
product \(U\), so its real part in sum is at least \(\sqrt{|U|}\).
The second uses the pair with product \(V\). Since
\(|U|,|V|\ge q e^{-1/128}\), the asserted estimate follows.

By induction the log ratios throughout the product satisfy
\[
 |z(s)-z(0)|\le 12 |s|/\sqrt q <1/8 .
\]
For the induction step integrate first in \(s\) with \(z(0)\) fixed,
then in \(z\) at the new \(s\). The bound follows from the geometric
series for the displayed contraction. This simultaneously guarantees that
every update is analytic throughout the disk. Each log scalar varies by
at most \(2|s|+24|s|/\sqrt q\). Thus the sum of the \(n\) log scalar
increments gives an analytic branch
\(L(s)=\log(P(U,V)/P(u,v))\) with \(L(0)=0\) and \(|L(s)|\le n\).

Cauchy's coefficient bound gives \(|[s^j]L|\le n/R^j\). Its coefficients
are real and \(L'(0)=h\cdot k\). For \(0\le w\le\rho=R/(2n^{1/3})\), the
imaginary part of \(L(iw)-iw h\cdot k\) is bounded in modulus by
\(n(w/R)^3/(1-w/R)\le1/4\), since the quadratic term is real.
Exponentiation proves (4).

## From Fourier estimates to the raw inequality

For nonzero integral \(d\) of norm at most \(2n\), Fourier inversion gives
\[
 p(k)-\tfrac12(p(k+d)+p(k-d))
 =\int_{[-\pi,\pi]^2}\Re\phi(\theta)(1-\cos(d\cdot\theta))
                   \frac{d\theta}{(2\pi)^2}.
\]
On the ball of radius \(1/(4n)\), the support bound and \(\|k\|\le n\)
give \(\Re\phi\ge1/2\), and the other factor is at least
\((d\cdot\theta)^2/4\). This ball contributes at least
\(\|d\|^2/(32768\pi n^4)\), by integrating the square over the disk.
A negative contribution can arise only outside the ball of radius \(\rho\)
by (4), and its magnitude is at most
\[
 2\exp\left(-\frac{n^{1/3}q^4}{324\pi^2\,256^2}\right)
\]
by (3). This is smaller than the positive contribution by (1).
The arithmetic-geometric mean inequality now gives
\(p(k)^2>p(k-d)p(k+d)\). The exponential factors cancel exactly, giving
the raw assertion. Positivity at \(k\) also follows, so larger \(d\) pose
no problem since both endpoints then have zero mass.

Finally, for \(r\ge21n/\log n\), we have
\(q_0\ge n^{-\sqrt2\log(3)/21}\ge n^{-1/13}\), so the left side of
(1) grows at least as a positive constant times \(n^{1/39}\).
The boundary strip has \(O(n^2/\log n)\) lattice points by thickening
its at most four edges by the strip width plus one. The polygon area is
\((n^2-ab)/2\ge(n^2-(n+1)^2/4)/2\). Covering by unit squares shows that
removing any fixed-width strip still leaves \(\Omega(n^2)\) lattice points,
each the center of a valid triple in each required direction if that width
exceeds \(\sqrt2\). These bounds prove the claimed uniform proportion.

No part of this proof settles all boundary strips, and the existence of an
asymptotic threshold does not discharge the finite range below it.

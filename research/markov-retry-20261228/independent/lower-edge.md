# The lower sloping side is the only possible asymptotic obstruction

This paper proof supplements [the quantitative interior argument](bulk.md).
It concerns the same unnormalized coefficients and is unverified in Lean.
The result leaves unbounded cases near the lower sloping side.

**Theorem.** For each \(\epsilon>0\) there is \(N(\epsilon)\) such that for
every middle label of degree \(n=a+b-1\ge N(\epsilon)\) and every lattice
point \(k=(i,j)\in D\) with
\[
 \delta(k)=\frac{bi+aj-ab}{\sqrt{a^2+b^2}}\ge\epsilon n,          \tag{5}
\]
the coefficient \(A(k)\) is positive and strictly log-concave in each of
the three directions of the pinned root. There is **no** lower bound on
\(i\), \(j\), or \(n-i-j\). In particular any sequence of violating triples
of unbounded degree must have \(\delta(k)/n\to 0\) along degrees tending
to infinity.

## Homogeneous model and choice of scale

Homogenize (2) of [the interior argument](bulk.md) by multiplying every
projector by \(w\). The weight variables \(u,v,w\) now count exactly
\(i,j,n-i-j\). On the three faces with a zero count, the specializations
are respectively
\[
 P(0,v,w)=v^b(v+w)^{a-1},\quad
 P(u,0,w)=u^a(u+w)^{b-1},\quad
 P(u,v,0)=(u+v)^n .
\]
These follow directly by staying in the only state with a nonzero initial
weight and nonzero incoming weight in the first two cases, and using only
\(J\) in the last. They give the asserted inequalities there by strict
binomial log-concavity, with the zero extension.

Suppose a sequence of counterexamples has \(n\to\infty\) and satisfies
(5). The three counts may now be assumed positive, so choose the positive
tilt with mean \(k\) constructed in the interior argument, initially with
\(w=1\). For its minimized objective \(f\),
\[
 f\le n\log3,\qquad
 f\ge\max_{l\text{ vertex of }D}(l-k)\cdot(\log u,\log v).
                                                               \tag{6}
\]
In particular
\[
 \max(u,v)\ge \exp(-\log(3)/\epsilon).
                                                               \tag{7}
\]
To see this when both are less than 1, put
\(\gamma=\min(-\log u,-\log v)\). If \(u\ge v\), the vertex
\((a,0)\) gives \(f\ge\gamma(i+j-a)\ge\gamma\delta(k)\).
For \(v\ge u\) put \(s=(-\log u)/\gamma\ge1\). The two lower vertices
give \(f\ge\gamma(si+j-\min(sa,b))\). Its minimum over \(s\ge1\)
occurs at \(1\) or \(b/a\), yielding \(\gamma(i+j-a)\) or
\(\gamma((b/a)i+j-b)\). Both are at least \(\gamma\delta(k)\), proving
(7).

Divide all weights by \(\max(u,v)\) and permute the states so that the
larger of \(u,v\) is the first state, of weight 1. Denote the other state
weight by \(x\le1\) and the projector weight by \(z\). This preserves the
tilted probability law by homogeneity. Pass to a subsequence with the same
ordering of states and \((x,z)\to(x_*,z_*)\), finite by (7). In these
coordinates
\[
 G_n(x,z)=(1,x)T_1\cdots T_{n-1}\mathbf1,\quad
 T_D=\begin{pmatrix}1+z&x\\1&x\end{pmatrix},\quad
 T_E=\begin{pmatrix}1&x\\1&x+z\end{pmatrix}.                     \tag{8}
\]
The random vector \(Y\) of exponents now counts the other state and the
projector. Its mean \(m=(m_1,m_2)\) is the corresponding pair of positive
integer counts. Each required direction becomes a fixed nonzero
\(d\in\{0,\pm1\}^2\), after passing to a further subsequence as needed.

If \(x_*,z_*>0\), the interior proof applies directly from (3) onward,
because its \(q\) is bounded below. Hence take \(x_*z_*=0\).

## Uniform control of the products

If \(x_*=0\), then \(m_1=o(n)\). Indeed, a pure power of the first
state of degree \(n\) occurs. In the normalized variables (6) therefore
gives
\[
 m_1\log(1/x)\le n\log3+m_2\max(0,\log z).
\]
In this case the runs of \(E\)'s have uniformly bounded length. When the
first state is \(u\), the \(E\)'s are isolated copies of \(C_0\) in the
source word. When it is \(v\), we have \(i=m_1=o(n)\), and
\(\delta(k)\le i+a n/\sqrt{a^2+b^2}\) forces \(a/n\) bounded away from
zero, using \(b\ge(n+1)/2\).
The runs of \(A_0\)'s then have length at most \(1+b/a\). In fact, before
the first right step the two endpoint words are
\(A_0,A_0^q C_0\), starting at \(q=1\). After that step both endpoints
and all subsequent middles are concatenations of the two blocks
\(A_0^{q+1} C_0,A_0^q C_0\). Their mean number of \(A_0\)'s per
\(C_0\) lies in \([q,q+1]\). If there is no such step, the middle has
just one \(C_0\) and the run bound holds as well. Peeling the ends cannot
increase any run.

Two uniform estimates follow. Constants below may depend on the limiting
subsequence.

1. **Analyticity.** On a fixed complex polydisk about \((x_*,z_*)\),
   \(G_n\) has a holomorphic logarithm \(H_n\) real on positive arguments
   and bounded in modulus by \(C n\). All derivatives of each fixed order
   are consequently \(O(n)\) on a smaller fixed polydisk.

   To prove this, multiply from the right as in the interior argument, now
   keeping the ordinary ratio \(r\) of the second component to the first.
   The maps for \(T_D,T_E\) are
   \[
   r\mapsto\frac{1+xr}{1+z+xr},\qquad
   r\mapsto\frac{1+(x+z)r}{1+xr}.
   \]
   If \(z_*=0\), each sends every nonnegative input to 1 at the limit.
   If \(x_*=0\), each \(D\) resets the ratio to \(1/(1+z_*)\)
   independently of the input at the limit. Partition into consecutive
   blocks of length one more than the run bound in this latter case,
   leaving a possibly shorter block on the left. In the former case use
   length one. All full block maps at the limiting weights are constant.
   Their finitely many positive outputs, together with 1, form a finite
   set \(B\). For inputs in sufficiently small closed complex disks around
   \(B\), the scalar first component of every block applied to \((1,r)^t\)
   has strictly positive real part at the limit by continuity. The same
   holds for the boundary row times any possible short block. The constant
   maps remain constant there at the limit by their rational formulas.
   Compactness and continuity yield a fixed parameter polydisk where all
   full blocks map this union of closed disks into itself, and all those
   scalar factors remain in a compact subset of the right half-plane.
   Starting with \(r=1\), sum their principal logs to obtain \(H_n\).
   This proves the estimate, including the derivative bounds by Cauchy's
   formula.

2. **Decay.** For \(\theta\in[-\pi,\pi]^2\) the centered characteristic
   function satisfies, with \(c>0\),
   \[
   |\phi_n(\theta)|\le
   \exp[-cn(x\theta_1^2+z\theta_2^2)].                          \tag{9}
   \]
   If \(x_* >0\), use consecutive triples, fixing both endpoint states.
   Let \(h\) be the first transfer's incoming weight to the middle
   projector's state, and \(y\) the weight of the ending state. The
   three contributions \(hy,hyx,hyz\) occur by choosing \(J\), then
   respectively \(J\) into the first state, \(J\) into the second, or the
   projector, then \(J\) into the ending state. Since \(x\) stays bounded
   below, \(h,y\) do also. The whole positive entry is bounded above.

   If \(x_*=0\), let \(B_0\) exceed the bound for the runs of \(E\).
   In each consecutive group of \(2B_0+1\) transfers choose a subblock
   starting at its first position and ending in a \(D\), with another
   \(D\) strictly inside. This is possible by taking a \(D\) in each
   of the two successive groups of \(B_0\) positions after the first.
   For each entry the contributions \(y,yx,yz\) occur. Use only \(J\)
   into the first state before the final transfer, except at the interior
   \(D\) where the same three choices as above are available. End with
   \(J\) into the ending state. The whole entry is at most \(Cy\)
   because the last transfer is \(D\), whose second column has a common
   factor \(x\), and all lengths and weights are bounded.

   Thus in both cases a positive fraction of the \(n\) transfers furnish
   disjoint blocks with three selected masses at least \(c',c'x,c'z\)
   and phases \(w,we^{i\theta_1},we^{i\theta_2}\). The squared triangle
   argument used for (3) in the interior proof, now multiplying the two
   squared phase differences by \(x,z\), gives (9) since \(x+z\) is
   bounded. The other transfers are bounded by absolute values.

## Gaussian and Poisson limits under the same tilt

Write \(\lambda=(x,z)\), \(S_j=n\lambda_j\). The mean and covariance are
\[
 m_j=\lambda_j \partial_j H_n,\qquad
 V_{jk}=\mathbf1_{j=k}m_j+\lambda_j\lambda_k\partial_{jk}H_n .   \tag{10}
\]
Hence \(m_j\le C S_j\), so \(S_j\) stays bounded away from zero because
\(m_j\) is a positive integer. After subselection each \(S_j\) is bounded
or tends to infinity. Denote the two index sets by \(P,F\), respectively.
On \(P\) we may assume the integer \(m_j\) is constant. On \(F\), the
normalized covariance entries \(V_{jk}/\sqrt{S_j S_k}\) are bounded by
(10) and converge along a subsequence to a matrix \(Q\). This matrix is
positive definite when \(F\ne\varnothing\), since (9) expanded to second
order at zero gives \(V\ge 2c\operatorname{diag}(S_j)\).

Take \(\theta_j=\eta_j\in[-\pi,\pi]\) on \(P\) and
\(\theta_j=t_j/\sqrt{S_j}\) on \(F\). Pointwise,
\[
 \phi_n(\theta)\longrightarrow
 e^{-t^t Q t/2}
 \prod_{j\in P}\exp\{m_j(e^{i\eta_j}-1-i\eta_j)\}.             \tag{11}
\]
For detail, set \(\Delta_j=\lambda_j(e^{i\theta_j}-1)\). In
\(H_n(\lambda+\Delta)-H_n(\lambda)-i m\cdot\theta\) expand to second
order in \(\Delta\). Here \(\Delta_j=O(n^{-1})\) on \(P\) and
\(O(\sqrt{\lambda_j/n})\) on \(F\), for fixed \(t\). The third-order
error is \(O(n\|\Delta\|^3)=o(1)\), and quadratic terms touching \(P\)
are \(o(1)\). The linear terms on \(P\) give exactly the displayed
Poisson exponents. On \(F\), the centered linear terms give
\(-m_j\theta_j^2/2+O(S_j|\theta_j|^3)\). In the quadratic terms on
\(F\), replacing \(\Delta_j\) by \(i\lambda_j\theta_j\) costs \(o(1)\),
since each error is \(O(1/n)\). Equation (10) gives the asserted Gaussian
exponent. This proves (11) without any distributional approximation
hypothesis.

## Strict comparison

Fourier inversion as in the interior proof compares the central tilted
probability to the average at the two neighbors. After multiplying the
difference by \(\prod_{j\in F}\sqrt{S_j}\), the integral is
\[
 \int \Re\phi_n(\theta)\,(1-\cos(d\cdot\theta))
           \frac{dt\,d\eta}{(2\pi)^2}.
\]
Use zero extension beyond the expanding domains in \(t\). The bound (9)
supplies an integrable envelope \(2e^{-c\|t\|^2}\).

If \(d_P\ne0\), dominated convergence gives a positive Gaussian integral
factor times the probability gap at the mean versus the two shifts
\(\pm d_P\) for the independent Poisson variables of (11). This gap is
strictly positive. At a positive integer mean \(m\) a Poisson mass has
ratio 1 to the mass one step below and the mass one step above has ratio
\(m/(m+1)<1\) to the central mass. At least one of the two joint shifts
contains an upward step, and neither increases the mass.

If \(d_P=0\), further divide the integral by
\(B_n=\sum_{j\in F} d_j^2/S_j>0\). The vectors with entries
\(d_j/\sqrt{S_j B_n}\) converge along a subsequence to a unit vector \(e\).
The adjusted cosine factor is bounded by \(\|t\|^2/2\) and converges to
\((e\cdot t)^2/2\). The limit is the positive central Poisson mass times
a strictly positive Gaussian second moment integral. Empty factors in both
cases are interpreted as 1.

Thus the strict arithmetic mean comparison holds eventually along the
subsequence. It gives positivity and strict log-concavity by the arithmetic
and geometric means and exact cancellation of the tilt factors. This
contradicts the counterexamples and proves the theorem.

The argument neither resolves sequences for which (5) fails at every fixed
\(\epsilon>0\) nor supplies a certified finite cutoff. Those cases and
a full formal verification are open here.

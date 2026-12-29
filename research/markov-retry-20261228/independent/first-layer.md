# Exact diagonal comparisons within one unit of the lower supporting line

This is a paper proof without Lean verification. It uses the full-word
conjugation in [entropy.md](entropy.md) and does not use asymptotics.

Write \(g=b-a\), \(D=bi+aj-ab\), and \(s=i+j-a\). Consider a triple
centered at \((i,j)\) in direction \((1,-1)\), with the three polygon
guards and
\[
             0\le D-g,\qquad D+g<a.                            \tag{18}
\]
In particular, all three positions are at distance less than one from the
lower supporting line. Then \(1\le s\le g\), and the raw log-concavity
inequality holds in either of the following cases.

* \(s\in\{g,g-1,g-2\}\). These are the lines \(i+j=b,b-1,b-2\).
* \(\lfloor D/g\rfloor\ge 2s+(2s)^{3/2}\). Here the inequality is strict.

The second condition is only a convenient sufficient bound. Both cases
allow \(a,b,g,s\) to grow without limit. The proof gives the exact
coefficients for every \(0\le D<a\), including the remaining centers.

## Compressing the trace modulo a power

Put \(m=a+b\) and take \(t=T^m\) in the conjugation of [entropy.md](entropy.md),
so \(u=T^b,v=T^a\). The trace of the changed product equals
\[
 (1+T^a+T^b)\sum_{i,j} A(i,j)T^{bi+aj-ab}.
\]
The changed matrices have no negative powers, hence the sum also has no
negative powers. Thus modulo \(T^a\) the trace itself gives the sum.
For \(0<D<a\) a nonnegative pair giving this exponent must have
\(i<a,j<b\). Such a pair is unique whenever it exists, since two pairs
would differ by a multiple of \((a,-b)\). For \(D=0\) the two vertices
\((a,0),(0,b)\) have coefficient 1 each by the binomial faces.
For a triple satisfying (18), at its center \(0<D<a\), and
\(D=bs-gj\) forces \(s\ge1\). Also \(D=gi+a(i+j-b)\) forces
\(i+j\le b\). This proves the asserted range for \(s\).

Let \(U_e=I+T^e E_{12}\) and \(L_e=I+T^e E_{21}\).
At site \(p\in\mathbb Z/m\mathbb Z\) write \(h=ap\bmod m\) as a least
nonnegative residue. The two matrices of the conjugated product factor as
\[
 L_{b-h}U_h\quad(h<b),\qquad U_{h-b}L_{m-h}\quad(h\ge b).
\]
Read the product cyclically inside its trace. Two like shears commute.
Opposite shears \(U_e,L_f\) commute modulo \(T^a\) if \(e+f\ge a\).

For each surviving \(U_e\), \(0\le e<a\), its two occurrences are at
sites with residues \(b+e,e\), consecutive in this order. Group both
at the site of residue \(e\). For \(L_f\), \(1\le f<a\), its occurrences
are at residues \(b-f,m-f\), also consecutive. Group both at residue
\(m-f\). To justify these moves, any opposite pair that cannot commute
has \(0<e+f<a\), so its two destination sites are neither equal nor
neighbors, since neighboring residues differ by \(a\) or \(-b\) modulo
\(m\). Their two closed arcs from the preceding site to the destination
are disjoint. Hence no noncommuting pair crosses during the grouping.
More explicitly, motions around a circle can be implemented by adjacent
swaps whenever two ordered factors cross and cyclic changes of the initial
factor. Ties can be resolved in either order for commuting factors.

Call the signed residue \(d=e\) for an upper shear and \(d=-f\) for a
lower shear. At its destination site \(p\), the integer
\[
 y=(gp+2d)/m
\]
exists because \(g=m-2a\) and \(ap\equiv d\pmod m\). It satisfies
\(d\equiv ay\pmod g\), by writing \(d=ap-cm\), so \(y=p-2c\).
Thus on the circle of circumference 1 its site is
\(p/m=y/g-2d/(gm)\). Move it to \(y/g\). A noncommuting opposite pair
with distinct destinations cannot cross during this second motion, since
its relative displacement is \(2(e+f)/(gm)<1/g\), the minimum distinct
destination spacing. Within each destination the upper shears approach
from the left and the lower ones from the right. Place the upper ones
first. This gives the same trace modulo \(T^a\).

Set \(q=T^g\), \(R=a\bmod g\), \(r_y=ay\bmod g\). As \(y\) ranges from
0 to \(g-1\), the grouped products are
\[
 M_y=
 \begin{pmatrix}1&2T^{r_y}/(1-q)\\0&1\end{pmatrix}
 \begin{pmatrix}1&0\\2T^{g-r_y}/(1-q)&1\end{pmatrix}
 =
 \begin{pmatrix}
 (1+q)^2/(1-q)^2&2T^{r_y}/(1-q)\\
 2T^{g-r_y}/(1-q)&1
 \end{pmatrix}.
\]
Indeed the two copies of each shear add, and geometric extension of their
exponents changes nothing modulo \(T^a\). All inverses are formal series
with unit constant denominator.

## A positive formula for each diagonal

In the cyclic trace of the \(M_y\)'s, let \(P\) be the subset of input
sites in the first state. Put \(s'=|P|\), and let \(k\) be the number
of transitions from first to second, equal to the number in reverse.
Write \(w(P)\) for the number of sites of \(P\) with \(r_y<R\).
The total exponent from the off-diagonal monomials is
\[
 E=gk+\sum_{y\in P}(r_y-r_{y-1})
   =gk+s'R-gw(P).
\]
Indeed a first-to-second transition contributes \(r_y\), a second-to-first
transition contributes \(g-r_y\), and indices are cyclic. Thus
\(0\le E\le 2kg\). The summand is
\[
 T^E 4^k(1+q)^{2(s'-k)}(1-q)^{-2s'} .
\]
The residue \(D\equiv as\pmod g\) fixes \(s'=s\) for \(1\le s<g\),
since \(\gcd(a,g)=1\). For \(s=g\) the all-second choice contributes
only the extra vertex at \(D=0\), namely \((a,0)\) on the line \(s=0\).
The all-first choice gives the coefficient at \((0,b)\) for \(s=g,D=0\).

Consequently for any polygon position with \(1\le s\le g\), \(0\le D<a\),
and \(l=\lfloor D/g\rfloor\), the exact raw coefficient is
\[
 A(i,j)=[q^l]\frac{H_s(q)}{(1-q)^{2s}},\qquad
 H_s(q)=\sum_{|P|=s}4^k q^{\lfloor E/g\rfloor}(1+q)^{2(s-k)}. \tag{19}
\]
All coefficients of \(H_s\) are nonnegative and its degree is at most \(2s\).
The three positions in (18) correspond to indices \(l-1,l,l+1\).

## Three lines with factored series

For \(s=g\), \(H_s=(1+q)^{2g}\). For \(s=g-1\ge1\), the single missing
site has residue less than \(R\) in \(R\) cases, and otherwise in the
remaining \(g-R\) cases it contributes no wrap. This gives
\[
 H_s=4(1+q)^{2(g-2)}((g-R)+Rq).
\]
For \(s=g-2\ge1\) there are two missing sites. When \(g=3\), they are
always adjacent. Then \(s=1\) and the expression in (19) has the form
\(4(R+(g-R)q)\), which is log-concave.

For \(g\ge4\) let \(p=g-R,r=R\). The two missing sites are either
adjacent with \(k=1\), or nonadjacent with \(k=2\). The generating
polynomial for adjacent pairs by the number of missing wraps is
\[
 J(q)=(p-r)_++2\min(p,r)q+(r-p)_+q^2.
\]
Indeed consecutive residues differ by \(R\) modulo \(g\), and the overlap
of the interval \([0,R)\) with its translate by \(R\) has size
\((2R-g)_+\). The same count for the other interval gives the constant
term. For arbitrary distinct pairs the polynomial is
\(K(q)=\binom p2+prq+\binom r2 q^2\).
Since the lost exponents are determined by the missing wraps, (19) gives
\[
 H_s=4q^{\lfloor (g-2R)/g\rfloor}(1+q)^{2(g-4)}
       \big((1+q)^2 J(q)+4q(K(q)-J(q))\big).
\]
When \(p<r\) the bracket has a factor \(q\), so the expression retains
only nonnegative exponents. Swapping \(p,r\) reverses the bracket in
degree four. It therefore suffices to check the bracket when \(p\ge r\).
Its coefficients through degree three are
\[
 p-r,\quad 2p^2-4p+4r,\quad 4pr+p-5r,\quad 2r^2,
\]
and its fourth coefficient is zero. The second lies between \(p^2\) and
\(2p^2\), the third is at least \(2pr\) for \(p\ge2\), and
\[
 (p-r)(4pr+p-5r)\le p^3+p^2\le p^4.
\]
These prove both nontrivial log-concavity comparisons.

All the factors used here have nonnegative log-concave coefficients with
interval support, including \((1-q)^{-1}\). Products preserve this
property. For completeness the lower triangular Toeplitz matrix of each
sequence has nonnegative minors of order two by the decreasing ratios
on its support and the boundary zeros. Multiplication gives the matrix
of the convolution, and its minors are nonnegative by Cauchy–Binet on
finite leading sections. Supports add as intervals. This proves the first
case of the theorem.

## A range on every line

Write \(p=2s-1\), \(H_s=\sum_{h=0}^{2s} c_h q^h\) and let
\(F_l=[q^l]H_s/(1-q)^{2s}\). For \(l>2s\) put probability weights on
\(h\) proportional to \(c_h\binom{l-h+p}p\). With
\(X=1/(l-h+p)\), \(Y=1/(l-h+1)\) the binomial ratios give
\[
 \frac{F_{l-1}}{F_l}=1-p\,\mathbb E X,\qquad
 \frac{F_{l+1}}{F_l}=1+p\,\mathbb E Y .
\]
As \(Y-X=(p-1)XY\), the strict gap is equivalent to
\[
 (p-1)\operatorname{Cov}(X,Y)<\mathbb E X\,\mathbb E Y.
\]
Each variable has range width at most its mean times
\(2s/(l-2s)\), by comparing its largest and smallest values. The
covariance is at most the product of the widths. If
\(l-2s\ge(2s)^{3/2}\), the relative left side is thus at most
\((p-1)/(2s)<1\), proving the second case.

This result uses only the first layer \(D<a\). Neither higher layers
nor the horizontal and vertical comparisons follow from (19).

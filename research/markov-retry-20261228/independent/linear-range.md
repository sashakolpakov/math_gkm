# A linear first-layer bound for every gap and residue

This paper proof improves the large-index criterion of
[first-layer.md](first-layer.md). It has no Lean verification.

**Theorem.** For all \(g,R,s\) in (19), the sequence
\(F_l=[q^l] H_s(q)/(1-q)^{2s}\) is strictly log-concave at every
\(l\ge 5s\). Here positivity is asserted at those indices and their
neighbors. In particular this gives the strict raw diagonal inequality
for all triples in (18) with \(\lfloor D/g\rfloor\ge5s\).
The comparison below uses only the fact that the wrap indicators are
binary, and imposes no gap cutoff.

## Exponential tilting of the numerator

Write \(H_s(q)=\sum_h c_h q^h\) and \(\nu_q(h)=c_h q^h/H_s(q)\).
We first prove
\[
 \operatorname{Var}_{\nu_q}(h)\le 2s\quad(3/5\le q\le1).       \tag{20}
\]
The all-first case \(s=g\) follows from the binomial formula. Otherwise
let \(P\) range over the \(s\)-subsets of the cycle. Set \(A(P)=s-k\),
the number of cycle edges with both ends in \(P\), and write \(w(P)\)
for the number of wrap sites in \(P\). From (19) the summand of \(P\)
at \(q\) is
\[
 4^s q^{s+\lfloor sR/g\rfloor-w(P)} \alpha^{A(P)},\qquad
 \alpha=\frac{(1+q)^2}{4q}.
\]
Draw \(P\) with probability proportional to this weight, then draw
\(h\) conditionally as
\[
 s-A(P)+\lfloor sR/g\rfloor-w(P)
       +\operatorname{Binomial}(2A(P),q/(1+q)).
\]
This produces exactly \(\nu_q\). The conditional variance is at most
\(s/2\). The conditional mean is
\[
 f(P)=s+\lfloor sR/g\rfloor-w(P)+\frac{q-1}{q+1} A(P).
\]
Replacing one site of \(P\) changes \(w(P)\) by at most 1 and \(A(P)\)
by at most 2. Hence \(f\) has Lipschitz constant at most \(3/2\)
in the distance counting the minimum number of replacements.

## Contraction on fixed-size subsets

Work with \(B=P\) or its complement, whichever has smaller size
\(u=\min(s,g-s)\). Taking the complement preserves distances.
Its law has the form
\[
 \mu(B)\propto \alpha^{A(B)}\prod_{i\in B} a_i,
 \qquad 1\le a_i\le1/q,\quad 1\le\alpha\le16/15 .
\]
For the complement, use \(A(P)=g-2u+A(B)\), and rescale the single-site
weights \(q^{\mathbf1_{i\text{ wrap}}}\) by the common factor \(1/q\).

Consider the following reversible chain. Remove a uniformly random site of
\(B\), then choose the site to insert into the resulting set \(C\)
among all \(M=g-u+1\) available sites, proportionally to
\[
                 b_i(C)=a_i\alpha^{d_i(C)},
\]
where \(d_i(C)\) counts neighbors of \(i\) in \(C\).
This is the conditional law of the removed site given \(C\) in stationarity,
so detailed balance holds. All single replacements are possible.

For two sets differing by one replacement, with probability \(1/u\)
remove their differing sites and reinsert identically, giving equal
outputs. Otherwise remove the same common site. The reduced sets \(C,C'\)
still differ by one replacement. This latter case requires \(u\ge2\),
hence \(g\ge4\). Couple the two insertion distributions by matching their
common mass at each available site and then coupling the residual masses
arbitrarily. If the two insertions agree, or at least one is at a site
available on just one side, the final distance is at most 1. The only
possible distance 2 occurs when both sites are available in both sets and
are different.

To bound this last probability assume, by swapping the two sides if needed,
that the sum of insertion weights for \(C\) is at least that for \(C'\).
On any shared available site, positive residual probability on the \(C\)
side is at most
\[
             (b_i(C)-b_i(C'))_+/M.
\]
It can occur only on the at most two neighbors of the unique site of
\(C\setminus C'\). For each such site the two neighbor counts differ by
at most one, so the numerator is at most \(\alpha(\alpha-1)/q\).
The chance of distance 2 is therefore at most
\[
 \frac{2\alpha(\alpha-1)}{qM}
 \le\frac{32}{135M}<\frac1{4M}.
\]
The expected distance after one step is at most
\((1-1/u)(1+1/(4M))\le1-3/(4u)\), using \(M\ge u\).
For \(u=1\) the first coupling already gives distance zero.

It follows that the transition operator multiplies Lipschitz constants by
at most \(1-3/(4u)\), first on adjacent sets and then by chaining along
a shortest path. Every nonconstant eigenfunction thus has eigenvalue of
modulus at most \(1-3/(4u)\). By reversibility the finite-dimensional
spectral theorem gives, for a stationary step \(B\to B'\),
\[
 \operatorname{Var}_\mu(f)
 \le\frac{4u}{3}\cdot\frac12\mathbb E[(f(B)-f(B'))^2]
 \le\frac{3u}{2}.
\]
Here \(f\) is composed with complementation when required, and a step moves
by at most one replacement. The total variance now gives (20).

## Passing to the binomial weights at the desired coefficient

Set \(p=2s-1\). The probability measure relevant to the comparison of
\(F_l\) is \(\mu_l(h)\propto c_h\binom{l-h+p}{p}\), with \(0\le h\le2s\).
The ratios of successive binomial weights are
\[
 \frac{l-h}{l-h+p}\quad(0\le h<2s).
\]
They decrease with \(h\), and for \(l\ge5s\) they lie in \([3/5,1]\).
The mean of \(\mu_l\) is consequently between the means of \(\nu_{3/5}\)
and \(\nu_1\). Indeed the density ratio relative to the first law is
increasing on the common support, and that relative to the second is
decreasing. The mean bounds follow by taking the covariance of that ratio
with the coordinate under each reference law. Thus some \(q\in[3/5,1]\)
gives the same mean by continuity.

For this \(q\), the density ratio \(\mu_l/\nu_q\) on the common support
is the restriction of a log-concave sequence, by the same binomial ratios.
Hence the signed difference \(\mu_l-\nu_q\) is positive only in a central
interval and nonpositive outside, with nonnegative values throughout the
interval. If it is nonzero, take \(a,b\) to be the least and greatest
indices where it is positive. Its sum against \((h-a)(h-b)\) is
nonpositive. Since total mass and first moment cancel, this shows
\(\operatorname{Var}_{\mu_l}(h)\le\operatorname{Var}_{\nu_q}(h)\le2s\).

Finally use the covariance criterion at the end of
[first-layer.md](first-layer.md). For \(X=1/(l-h+p)\), \(Y=1/(l-h+1)\)
under \(\mu_l\), the Lipschitz constants are at most \((l-1)^{-2}\) and
\((l-2s+1)^{-2}\), respectively. Taking independent copies and expanding
the covariance as half the expected product of differences yields
\[
 \frac{(p-1)\operatorname{Cov}(X,Y)}{\mathbb E X\,\mathbb E Y}
 \le\frac{4s^2(l+2s-1)(l+1)}{(l-1)^2(l-2s+1)^2}
 \le\frac{6s^2}{(l-2s)^2}\le\frac23 .
\]
Here \((l-1)(l-2s+1)\ge l(l-2s)\) and
\((l+2s-1)(l+1)\le(3/2)l^2\) for \(l\ge5s\).
This proves the strict inequality. The small indices outside the preceding
exact cases and the higher layers remain open in this argument.

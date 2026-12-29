# All first-layer diagonals in two residue classes, with no gap cutoff

Use (18)–(19) in [first-layer.md](first-layer.md). If
\(g=b-a\ge2\) and \(a\equiv\pm1\pmod g\), every diagonal triple
in (18) satisfies the raw log-concavity inequality. In fact each numerator
\(H_s\) of (19) is real-rooted with negative roots. The case \(g=1\)
already has \(H_1=(1+q)^2\). This is a paper proof without Lean verification.

The all-first choice gives \(H_g=(1+q)^{2g}\), so fix \(0<s<g\).
Put \(t=g-s\). In a cyclic sequence with \(s\) first-state sites,
\(t\) second-state sites and \(k\) runs of each state, the number of
possibilities is
\[
 N_k=\frac gk\binom{s-1}{k-1}\binom{t-1}{k-1}.
\]
Indeed one can choose a marked first-state run start in \(g\) ways
and then choose two ordered compositions giving the positive run lengths.
Each unmarked sequence has exactly \(k\) possible marks.
For each fixed \(k\), exactly the fraction \(s/g\) of the sequences
contain a specified site in their first-state set. This follows by rotation
and counting the \(sN_k\) incidences between sequences and first-state sites.

When \(R=a\bmod g=1\), precisely one site is a wrap. Thus the exponent
\(\lfloor E/g\rfloor=k+\lfloor sR/g\rfloor-w(P)\) in (19) is \(k-1\)
for the fraction \(s/g\) and \(k\) for the fraction \(t/g\).
When \(R=g-1\), precisely one site is a nonwrap. Now the exponent is
\(k\) for the fraction \(s/g\) containing this site, and \(k-1\)
otherwise. Consequently, putting \(u=\min(s,t),v=\max(s,t)\),
\[
 \begin{aligned}
 B(x)&=\sum_{j=0}^{u-1}\frac1{j+1}
          \binom{u-1}j\binom{v-1}j x^j,\\
 H_s(q)&=4 L(q)(1+q)^{2(s-1)}
            B\!\left(\frac{4q}{(1+q)^2}\right),\\
 L(q)&=\begin{cases}s+tq & R=1,\\ t+sq & R=g-1.\end{cases}
 \end{aligned}
\]
For \(g=2\) the two expressions agree since \(s=t=1\).

The roots of \(B\) are all negative. A direct proof uses
\[
 \frac1{(u-1)!}\frac{d^{u-1}}{dy^{u-1}}
           \left[y^u(y-1)^{v-1}\right]
   =u\,y(y-1)^{v-1}B\!\left(\frac{y}{y-1}\right).
\]
This follows by the product rule since
\(\binom{u}{j+1}=u\binom{u-1}{j}/(j+1)\).
By repeated Rolle's theorem with multiplicities all \(v\) roots of
the derivative belong to \([0,1]\). Exactly one is at zero and exactly
\(v-u\) at one, by the endpoint multiplicities before differentiation.
The remaining \(u-1\) roots give negative roots of \(B\), counting
multiplicities since the substitution has nonzero derivative there.

As \(B(0)=1\), factor it as \(\prod_{j=1}^{u-1}(1+\lambda_j x)\)
with \(\lambda_j>0\). We obtain
\[
 H_s(q)=4L(q)(1+q)^{2(s-u)}
         \prod_{j=1}^{u-1}\left((1+q)^2+4\lambda_j q\right).
\]
Each quadratic has two negative real roots, and each factor has positive
log-concave coefficients. Multiplying by \((1-q)^{-2s}\) preserves
coefficient log-concavity by the convolution argument of the first-layer
proof. Equation (19) gives the claimed raw inequalities for all these
labels and triples. For other residues the wrap count need not be
independent of run count, so this argument leaves those cases open.

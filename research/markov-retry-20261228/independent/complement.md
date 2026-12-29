# Two more diagonals by complementing the sites

Use the notation and hypotheses of [the first-layer argument](first-layer.md),
especially (18) and (19). The same raw diagonal log-concavity conclusion
holds when \(s=1\) or \(s=2\). These are the lines with
\(i+j=a+1\) and \(i+j=a+2\). The result only concerns triples
lying entirely in \(0\le D<a\). This corollary is a paper argument.

For \(0<s<g\) we have the identity
\[
 H_{g-s}(q)=q^{2s-1}(1+q)^{2(g-2s)}H_s(q^{-1}).
\]
Indeed, replace the subset \(P\) in (19) by its complement. The number
\(k\) of first-to-second transitions is unchanged, and the number of
wraps becomes \(R-w(P)\) since the residues permute the sites. Thus the
two exponents \(E\) add to \(2gk\). Neither exponent is divisible by
\(g\), because \(sR\not\equiv0\pmod g\). Their quotients rounded
down therefore add to \(2k-1\). Substitution into the two summands
gives the identity term by term in the Laurent rational functions.

For \(g\le3\), the claimed lines that occur already appear in the three
cases of the first-layer argument. Suppose \(g\ge4\). At \(s=1\) the
identity and the explicit formula for \(H_{g-1}\) give
\[
 H_1(q)=4\big(R+(g-R)q\big).
\]
At \(s=2\), write \(B(q)=(1+q)^2J(q)+4q(K(q)-J(q))\) for the bracket
in the two-missing-site calculation and
\(e=\lfloor(g-2R)/g\rfloor\). Substituting that calculation into the
identity cancels the binomial power exactly and gives
\[
 H_2(q)=4q^{3-e}B(q^{-1}).
\]
The bracket has nonnegative log-concave coefficients with interval
support. Reversal and an index shift preserve those properties. The
expression has no negative powers by (19). The cancellation is at the
level of the factored formula, so the argument does not require
log-concavity to survive division by a binomial.

In both cases convolution with the coefficients of \((1-q)^{-2s}\)
preserves log-concavity by the Toeplitz argument in the first-layer note.
Equation (19) now gives the claimed comparisons. In particular for
\(1\le b-a\le5\) these lines and the three earlier ones cover every
diagonal triple satisfying (18).

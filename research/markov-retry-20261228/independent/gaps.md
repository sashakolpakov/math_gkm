# A finite check for first-layer diagonals with unbounded labels

Assume the derivation of (19) in [first-layer.md](first-layer.md). For
every reduced label with \(1\le b-a\le48\), **every diagonal triple**
lying entirely in \(0\le bi+aj-ab<a\) satisfies the raw weak inequality.
There is no bound on \(a+b\) here. This result combines a paper argument
and an exhaustive integer calculation. It has no formal Lean certificate.

## Why a finite check suffices

Set \(g=b-a\). Once \(g\) is fixed, the polynomial \(H_s(q)\) in (19)
depends only on \(s\) and \(R=a\bmod g\). Coprimality gives
\(\gcd(g,R)=1\), including \((g,R)=(1,0)\). The allowed values of
\(s\) are 1 through \(g\). We check that each such polynomial has
nonnegative coefficients with interval support and is log-concave.
The coefficients of \((1-q)^{-2s}\) are also log-concave with interval
support. By the convolution argument in the first-layer note, the
**whole infinite series** in (19) has log-concave coefficients. Its
consecutive indices correspond to the three positions in the question
whenever (18) holds. This explains why the check suffices for arbitrarily
large labels, including arbitrarily large indices in the series.

## Computing the polynomials

Write \(\delta_y=1\) if \(Ry\bmod g<R\) and 0 otherwise. In increasing
order \(y=0,\ldots,g-1\), multiply the matrices
\[
 N_y(z,q)=\begin{pmatrix}
     z(1+q)^2 & 4zq \\
     q^{\delta_y} & q^{\delta_y}
   \end{pmatrix}.
\]
For \(1\le s\le g\),
\[
 [z^s]\operatorname{tr}\prod_y N_y
  = q^{R-\lfloor sR/g\rfloor} H_s(q).
\]
Indeed, a cyclic state sequence with first-state set \(P\), size
\(s\) and \(k\) transitions out of that state contributes
\[
 z^s 4^k q^{k+R-w(P)} (1+q)^{2(s-k)}.
\]
The factor from the second-state sites uses the fact that the total
number of wraps is \(R\). Now use
\(\lfloor E/g\rfloor=k+\lfloor sR/g\rfloor-w(P)\) from (19).
The all-second sequence contributes just \(q^R\).

The [verification script](../experimental/gap_certificate.py) keeps the
coefficients in \(z\) separate and evaluates at the integer
\(q=2^{3g+1}\). This encodes the polynomial exactly. All coefficients are
nonnegative and their sum for a fixed \(s\) is
\(\binom{g}{s}4^s\le 2^{3g}\), by evaluating the contribution of each
subset at 1. Hence no two coefficients carry into one another in base
\(2^{3g+1}\). The code divides out the monomial shift, checks the degree
and coefficient sum, verifies interval support, then checks every adjacent
log-concavity inequality including any zeros up to degree \(2s\).

From the repository root run

```sh
python3 -B -S research/markov-retry-20261228/experimental/gap_certificate.py
```

The run checked 712 pairs \((g,R)\), 22,963 polynomials and 833,273
inequalities. The 375 polynomials through gap 12 also matched direct
subset enumeration using [first_layer.py](../experimental/first_layer.py).
The cutoff 48 limits only this computation. No conclusion follows for
larger gaps without an additional argument.

# Markov 6.3 retry, 28 December 2026

**The full conjecture is open in this checkout.** The target is
[the clean Markov contract](../../contracts/markov-clean-v2.json) and
[its Lean definition](../../MathGKM/Markov.lean). The independent work
below uses the two raw exponents, the original polygon and all three
directions. The asymptotic argument has no Lean proof or completion receipt. These
notes and experiments were kept out of the fresh GKM worker seed.

## Hosted exploration completed on 29 December

The separate clean study used six hosted calls across two rounds. All
six admissions from the [Lean source](hosted/MarkovV2R02Final.lean)
passed compilation, independent kernel replay and premise inspection.
The [run summary](hosted/summary.json) gives their names and receipt
digests. Both automatic applications failed during Lean elaboration.

In particular, `reachable_support` proves that every reachable label
has zero coefficient when \(i+j>a+b-1\). The example at \(1/4\) in
`compensation_witness` gives the vertical triple \(2,3,4\). The
log-concavity gap is \(3^2-2\cdot4=1\), even though a stronger bound
proposed for the subtraction step fails there.

The conditional reduction `root_from_residuals` leaves three requirements
for all middle labels.

1. Horizontal and vertical log-concavity.
2. Diagonal log-concavity below the top edge.
3. The binomial coefficient formula on the top edge.

To check this source directly after restoring the pinned dependencies,
first run `lake build MathGKM.Markov`, then
`lake env lean research/markov-retry-20261228/hosted/MarkovV2R02Final.lean`
from the repository root.

## Where a counterexample could remain

For a middle label \(a/b\), let \(n=a+b-1\). The strongest
[paper argument](independent/entropy.md) gives an absolute constant
\(C>0\) such that a counterexample centered at \((i,j)\) would require
\[
0\le \frac{bi+aj-ab}{\sqrt{a^2+b^2}}\le \frac{Cn}{(\log n)^2}.
\]
The left side measures distance to the **line** containing the lower
sloping edge. Outside this strip the argument gives positivity and
strict log-concavity even for an arbitrary nonzero integer step.
Per label, the strip leaves at most an \(O((\log n)^{-2})\) fraction
of the valid triples in each of the three specified directions as
\(n\) tends to infinity. This is a statement about a fraction of
triples, with no numerical value for \(C\). The width can still grow
without bound. The finite search cannot fill this gap.

The proof builds in four steps.

1. [Interior](independent/bulk.md) derives a positive matrix product
   directly from both branches of the recurrence and estimates a
   centered Fourier integral after an exponential change of weights.
2. [Faces](independent/lower-edge.md) handles small counts using
   binomial formulas and Gaussian and Poisson limits.
3. [Quantitative estimates](independent/strip.md) control the errors
   as the center approaches the lower line.
4. [Sharper bound](independent/entropy.md) uses the order of the
   letters in each generated word to improve the bound on the
   tilted distribution and the size of the exceptional strip.

Two separate agent reviews checked the [argument and its scope](review.md)
and [the limiting cases](edge-review.md). Neither is a Lean check.
The initial matrix identities have precedents in the archived work
cited in the interior note. No priority claim is made.

## Results close to the lower line

There is a separate argument inside the exceptional strip. Write
\(D=bi+aj-ab\). If **all three positions** on a diagonal satisfy
\(0\le D<a\), [the first-layer formula](independent/first-layer.md)
expresses their coefficients as three consecutive terms of one series.
The formula gives diagonal log-concavity on \(i+j=b,b-1,b-2\) and in an
additional range on each line. [Complementing the selected sites](independent/complement.md)
adds \(i+j=a+1,a+2\). Together these cover all such diagonal triples
for \(1\le b-a\le5\).

An [exhaustive calculation of the numerators](independent/gaps.md)
extends that last conclusion to \(1\le b-a\le48\), for arbitrarily
large \(a+b\). It depends on the paper derivation of the formula.
The [direct cross-check](experimental/first_layer.py) compared 5,135
individual coefficients with the recurrence across 276 labels.
These comparisons leave the other directions and higher layers open.

Two further cases have no fixed gap cutoff. With \(g=b-a\) and
\(s=i+j-a\), the [cyclic run count](independent/one-wrap.md) handles
all first-layer diagonal triples for \(a\equiv\pm1\pmod g\).
The [variance estimate](independent/linear-range.md) gives strict
comparisons whenever \(\lfloor D/g\rfloor\ge5s\), for every residue.
The [independent review](review.md) checks both arguments.

In fact the diagonal comparisons are **strict** wherever the proof
establishes log-concavity of \(H_s\) with interval support. Here is
the extra argument suggested in review. In the notation of (19),
\(H_s(0)>0\). For \(s=g\) this follows from the explicit formula.
Otherwise take the \(s\) consecutive sites immediately after the site
with residue \(g-1\), in cyclic order. There is one transition out of
the chosen set. The number of wraps is
\(\lfloor(g-1+sR)/g\rfloor=\lceil sR/g\rceil\).
Since \(sR/g\) is nonintegral, (19) assigns this subset exponent zero.

Let \(B_\ell=\binom{2s+\ell-1}{\ell}\) for \(\ell\ge0\), extended by
zero below zero. In the product of the lower triangular Toeplitz matrices
of \(B\) and \(H_s\), take rows \(\ell,\ell+1\) and columns \(0,1\).
The Cauchy–Binet summand for intermediate indices \(0,1\) is
\[
 H_s(0)^2(B_\ell^2-B_{\ell-1}B_{\ell+1})>0,
\]
since \(B_{\ell+1}/B_\ell=1+(2s-1)/(\ell+1)\) strictly decreases.
All other summands are nonnegative. Thus the raw gap is positive.

## Lean and local GKM replay

[WordHeight.lean](formal/WordHeight.lean) proves a combinatorial lemma
from step 4 for every Boolean path. For a middle label with m = a+b,
the full word has length m and exactly a letters C. Its first j letters
contain exactly ⌊aj/m⌋ copies of C.

[AtFloor.lean](AtFloor.lean) derives the floor formula, handles the two
endpoints and states an equivalence between the exact contract root and
the remaining coefficient problem for words with that prefix formula.
The equivalence does not prove the coefficient problem.

Direct compilation against the unchanged Lean root succeeded for both
files. Lean reported only `propext`, `Classical.choice` and `Quot.sound`
for the prefix bounds, the floor formula and the equivalence.

Follow the [Lean commands](formal/README.md) for the direct checks.
The separate [local replay](local_replay.py) uses the ordinary macOS
sandboxed Lean validator. From the repository root, with the pinned
dependencies installed and the host process monitor available, run

```sh
/opt/homebrew/bin/python3 -B -S -u research/markov-retry-20261228/local_replay.py
```

It submits the reduction and the height lemma separately. The reuse
search must match the height lemma to the first premise, recheck the
application and leave `middle-coefficients` open. The three checks
each have a 1,800-second limit. The command prints a fresh directory
under `.scratch/`. A successful replay writes `summary.json` there.
Individual Lean outputs, reservations and any rejection stay in the
same directory. No model call, controller approval or proof of the
full root is generated by this replay.

In the [first local run](local_result.json), GKM accepted the reduction
and the height lemma as separate items. The automatic application passed
all eight compilations and eight kernel replays. Its final premise
inspection ran out of time, so the application was **not admitted**.
The recorded frontier remains `word-height`. Direct Lean compilation of
the equivalence above and automatic reuse have separate checks.

## Exact computations

The [sweep](experimental/result.json) through \(a+b\le128\) included
both endpoints and 2,510 middle labels. All 8,642,909 polygon points
had positive coefficients. In the vertical direction the label
\(1/127\) gives the nearly tight triple \(125,126,127\), with
\(126^2-125\cdot127=1\).

| Direction | Triples | Equalities | Violations |
| --- | ---: | ---: | ---: |
| Horizontal | 8,215,228 | 0 | 0 |
| Vertical | 8,215,228 | 0 | 0 |
| Constant sum | 8,322,712 | 0 | 0 |
| Total | 24,753,168 | 0 | 0 |

See [the computation notes](experimental/README.md) for reproduction
commands, independent counts, witness checks and two family formulas.
The additional standard-library check in [bridge.py](experimental/bridge.py)
verifies the residue word and evaluates the conjugated trace identity
at two integer specializations for every middle label in the sweep.
Run it with Python assertions enabled. These evaluations test the algebra,
without establishing the estimates used in the proof.

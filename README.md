# math_gkm: mathematical research with explicit proof boundaries

`math_gkm` is a machine-authored mathematical research experiment in the
**Gödel–Kolmogorov Machine (GKM)** lineage. A general LLM researcher chooses
representations, reads literature, runs experiments and develops Lean proofs;
retained records and independent review distinguish what was proposed, executed,
compiled, replayed and actually proved. The fixed [mission](MISSION.md) and
[design](docs/DESIGN.md) govern the project.

For a fresh checkout, clone this repository with `--depth 1`. The
[source checkout guide](docs/CLEAN_CHECKOUT.md) covers rebuilding dependencies,
the preserved proof sources and recovery of historical artifacts. Scratch
workspaces, runtime state and compilation products are excluded from the
current tree.

## Reuse-first GKM harness

The [GKM search guide](docs/GKM_SEARCH.md) covers the two-round offline fixture
and the live Gaussian profile. The exploration arm applies admitted Lean
theorems to open premises, checks closed proof paths automatically, and changes
its retry schedule when work stalls on the same obligation. The offline ledger
tracks retained Lean source growth and checked reuse. Exact-root verification
and independent correspondence review remain required for resolution.

The [December Markov retry](research/markov-retry-20261228/README.md)
completed two fresh exploration rounds. The harness admitted six Lean
results, including an upper bound on the total degree of every reachable
numerator. Conjecture 6.3 remains open.

## Current campaign: Gaussian-binomial quotient positivity

The [Gaussian proof archive](research/gaussian-quotient-20261031/README.md)
contains eight Lean-admitted results and their complete source-only reproduction
suite. The strongest positivity results cover all valid Gaussian quotients with
index gap two, and separately gap one, assuming exact polynomiality. These are
known published subcases; the full general conjecture remains unproved.

This clean-seed run used its own `gpt-6.1-sol` proposer. It completed three
research rounds and stopped at the per-file source-retention limit after two
numerical output files exceeded 8 MiB. No new open case is claimed. Sources,
pins and validation records are retained; compiled objects and caches are not
part of the new proof archive.

Fresh [reproduction on 1 November 2026](research/gaussian-quotient-20261031/checks/2026-11-01/SUMMARY.json) compiled and kernel-replayed all 26 modules and reproduced all eight original inspector artifacts.

The original Markov campaign remains archived. Its dated accounts below
predate the separate December retry.

## Concept-driver revision

The [concept-directed loop](docs/CONCEPT_DRIVER.md) connects source-review
diagnoses to subsequent proposals, reserves multi-round conceptual investigations
alongside ordinary proof work, and evaluates the resulting library package on
fixed independent obligations. Invalid comparisons remain inconclusive.
Complexity stays audit-only; typed gluing and exact Lean admission remain separate
from empirical research usefulness. This is an operator-engineered revision, not
a certified Goedel self-improvement. The dated launch records preserve its tests,
review, clean-seed comparison and actual activation status.

**Clean-seed concept campaign, through closed round 49:**
69 independently admitted results. All three original weak log-concavity directions
are now proved for every constant-left path of length `k >= 0`, with midpoint
label `(1, k + 2)`, at every index satisfying the original polygon conditions.
The coefficients remain raw integers, including zeros; the proof uses the
previously admitted exact coefficient formula. A checked conditional reduction
restricts the remaining interior obligation to paths containing at least one
right turn.

Two new universal structural bundles cover every constant-right path of length
`k >= 0`, with midpoint label `(k + 1, k + 2)`. For its actual midpoint polynomial
`M_k` and `T = U + V`, they prove the recurrence
`M_(k+2) = T(T+1) M_(k+1) - UV M_k`, exact coefficient-array recovery and
coefficient nonnegativity, and a homogeneous substitution giving every
total-degree layer. These structural bundles establish no additional
log-concavity inequality.

Round 32 adds two independently admitted lemmas. For all natural `1 <= h <= n`,
the sequence `binom(h+s,h) binom(n-s-1,h-1)` on `0 <= s <= n-h`, extended by
zero outside that interval, is nonnegative, has no internal zeros and is
log-concave. The second lemma is general: if the degree-`m` layer of an integer
bivariate polynomial is `(U+V)^b R`, where `m=b+r`, `R` is homogeneous of degree
`r`, and the coefficients of `R(U,1)` are nonnegative, have no internal zeros
and are log-concave, then that layer satisfies the antidiagonal log-concavity
inequalities.

Round 34 composes these results to prove the original antidiagonal inequality
for every constant-right path of length `k >= 0`, with midpoint label
`(k + 1, k + 2)`. For every natural `i,j`, if the three points `(i,j+2)`,
`(i+1,j+1)` and `(i+2,j)` satisfy the original polygon conditions, its actual
midpoint polynomial satisfies `c(i,j+2)c(i+2,j) <= c(i+1,j+1)^2`, including raw
zero coefficients. This supplies no new horizontal or vertical inequality for
that family, no arbitrary-path result and no discharge of a root obligation.

Round 35 adds a checked conditional reduction to the previous true-path
interior obligation. Its new residual still requires horizontal inequalities
with `j > 0` and vertical inequalities with `i > 0` for every path containing
`true`, with all three original polygon premises in each direction. It requires
antidiagonal inequalities only for paths also containing `false`, with the
original strict degree guard `i+j+2 < E.a+E.b-1` and all three polygon premises,
where `E` is the path's actual midpoint entry, with label `(E.a,E.b)`. These are
open hypotheses of the
reduction, not newly proved inequalities. The admitted constant-right theorem
supplies the all-`true` diagonal cases. The new residual, previous residuals and
root remain open. **Full Conjecture 6.3 remains open**.

Rounds 36–37 added exact separators to a stronger termwise midpoint criterion,
universal constant-right raw-coefficient recovery and a generic marginalization
theorem with explicit pointwise compatibility premises. These results supply no
new unconditional Markov log-concavity inequality.

Round 38 adds three independently admitted statements. At the actual
constant-right state with label `(4,5)`, the vertical triple `(4,0..2)` has
midpoint coefficients `[1,11,63]` and gap coefficients `[0,3,37]`. The proposed
cross-state condition fails because `37 > 33`, while the individual raw
log-concavity margins are `58` and `9`. A general conditional theorem proves
that nonnegative finitely supported integer sequences with individual adjacent
log-concavity and both cross-product inequalities retain log-concavity under
any nonnegative natural constant mixture. A separate auxiliary input
`A=1, B=U^2 V` satisfies those coordinate conditions, yet the specified positive
transfer produces coefficients `[1,0,1]`. It has no actual-family reachability
assertion. These results reject two stronger preservation criteria; they are
not counterexamples to the original conjecture and add no unconditional Markov
log-concavity coverage. All root and residual obligations remain open. See the
[exact scopes and reproduction limits](repro/README.md#historical-accepted-checkpoint-through-round-38).

Round 39 extends the conditional mixture theorem to finite families of integer
sequences with natural weights, pointwise nonnegativity, individual adjacent
log-concavity and both cross inequalities for every distinct pair. It also
proves the exact five-shift form of both actual-state updates. Coordinate
log-concavity of their outputs follows only from input nonnegativity, both
input coordinate inequalities and pairwise compatibility of every distinct
shifted pair, at all integer starts with zero extension. Those additional
premises remain unproved for actual states. A fixed auxiliary control shows
that the old unshifted conditions do not supply one of the shifted conditions;
it makes no actual-family reachability assertion. No new unconditional Markov
log-concavity coverage or root discharge follows. All 44 proof admissions were
committed before the recorded storage-guard stop. A subsequently reviewed storage
repair and continuation from the existing receipts completed the round-39 source
snapshot without replaying that research or changing its charged calls. Original
proof provenance remains unchanged.
See the [full hypotheses and reproduction boundary](repro/README.md#accepted-proof-checkpoint-through-round-39).

Round 40 adds a generic grouped-polynomial bridge, two fixed auxiliary
nonimplication controls, and a conditional horizontal/vertical theorem for every
constant-right path of length `k >= 0`. The bridge sums coefficient groups of
`A_1^2 - A_0*A_2`; it permits cancellation within each group. The actual-family
theorem retains **both universal horizontal and vertical grouped-sign
assumptions**, at every original polygon triple and every group index
`0 <= l <= 2(k+1)`. At that checkpoint these signs were unproved for the
actual family; round 41 below refutes the universal vertical premise. The two
controls separate sufficient conditions on auxiliary polynomials; they are not
Markov counterexamples. At that checkpoint, unconditional coverage remained all three
directions for constant-left paths and the antidiagonal direction for
constant-right paths. The root, all residual obligations and full arbitrary-path
Conjecture 6.3 remain open. See the
[exact hypotheses and retained reproduction inputs](repro/README.md#accepted-proof-checkpoint-through-round-40).

Round 41 proves that the proposed universal vertical grouped-sign premise is
**false on an actual constant-right path**. For `R^9`, with label `(10,11)`, the
original-polygon vertical triple `(10,0),(10,1),(10,2)` has group
`G(10,10,0,0,1,16)=81-84=-3`. Its raw coefficients are `1,29,642`, with positive
log-concavity margin `29^2-1*642=199`. Thus the round-40 conditional implication
remains valid, while this universal premise cannot establish the family result;
**the original Markov conjecture is not refuted**. Two further admissions give
exact guarded support/positivity formulas for individual weights and exact
reindexing and symmetrization along convolution indices `s+t=l`. These identities
make no grouped-sign or original log-concavity conclusion. No new general or
unbounded log-concavity coverage or root discharge follows; the strongest
unconditional family coverage remains unchanged. See the
[exact round-41 statements and reproduction boundary](repro/README.md#accepted-proof-checkpoint-through-round-41).

Round 42 adds an unconditional boundary-triple result for every natural
`n >= 2`. The actual midpoint of `replicate (n-1) true` has label `(n,n+1)`;
its three original-polygon points `(n,0),(n,1),(n,2)` satisfy strict vertical
log-concavity. Their raw coefficients are `1`, `3n-1` and
`(17n^2-45n+34)/2`, with doubled margin `n^2+33n-32 > 0`.
No grouped-sign premise is required. This proves one boundary triple uniformly
across an infinite family; it does not prove every horizontal or vertical
triple in that family or arbitrary-path log-concavity. Both new admissions
passed the original independent checks. The root and all residual obligations
remain open. See the
[exact round-42 statements and reproduction boundary](repro/README.md#accepted-proof-checkpoint-through-round-42).

Round 43 adds a checked conditional reduction using that corner theorem.
Its new residual asks for every previously required horizontal and mixed-path
antidiagonal inequality, and every previously required vertical inequality
except the proved constant-right corner. A proof of this new residual would
supply the prior round-35 obligation. The dependency graph retains every old
node and adds this checked step and one **open residual**; it closes no node.
This is a stitching result, with no additional unconditional log-concavity
coverage or proof of the general conjecture. See the
[exact residual and reproduction boundary](repro/README.md#accepted-proof-checkpoint-through-round-43).

Round 44 proves a general principle for finite signed data: if every negative
entry is compensated by the entry two indices later, still inside the finite
window, the total sum is nonnegative. Two fixed controls show that this
sufficient condition does not follow merely from a nonnegative total. Applied
to the actual constant-right family, it gives horizontal or vertical raw
log-concavity **conditional on that same Capacity premise** for the signed
coefficient groups at the triple. Every original polygon and unit-direction
guard is retained, including the empty-path corner and zero coefficients.
Uniform actual-family Capacity remains unproved; there is no new unconditional
log-concavity region, antidiagonal result or root discharge. The full conjecture
and all five proposition nodes remain open. See the
[exact round-44 hypotheses and reproduction boundary](repro/README.md#accepted-proof-checkpoint-through-round-44).

For every `n >= 1`, round 45 proves that every negative grouped defect has its
distance-two donor index inside the finite window, for either unit coordinate
direction whenever the base point lies in the original constant-right polygon. It also proves the
full Capacity condition at one fixed vertical corner for every `n >= 1`.
For general horizontal or vertical triples, the new conditional consumer now
requires only that each negative group be no larger in magnitude than its donor
two indices later: **index availability is proved; the uniform donor-size bound
remains open**. All three original polygon premises, unit-direction guards and
raw zero coefficients remain in that consumer. These results add no unconditional
log-concavity region or root discharge; all five proposition nodes and the full
conjecture remain open. See the
[exact round-45 scopes and reproduction boundary](repro/README.md#accepted-proof-checkpoint-through-round-45).

Round 46 proves an exact guarded reverse-weight formula for all natural
`n,h,i,j,s` with `n >= 1`, `h <= n` and `i+j=n+h`, including the degree-zero
layer and zero tails. A second identity expresses every horizontal signed group
of the actual constant-right family as a complete difference of two finite
convolutions, retaining `n >= 1` and all three original polygon premises, with
no bound on the natural group index. The exact sum windows, weight guards and
additive index condition remain explicit. These are algebraic identities, with
no sign, donor-size, Capacity or log-concavity conclusion, no new unconditional
region and no root reduction or discharge. All five proposition nodes remain
open. See the
[exact round-46 formulas and reproduction boundary](repro/README.md#accepted-proof-checkpoint-through-round-46).

Round 47 adds restricted boundary signs for the complete signed sum, a guarded
division-free recurrence for its binomial weights, and an exact two-row
finite-convolution decomposition retaining both boundary contributions.
The latter keeps the same shifted complete-sum term on both sides; it supplies
no sign comparison. The uniform interior donor-size comparison remains open.
These results add no unconditional actual-Markov log-concavity region or
root discharge. See the
[exact round-47 statements and reproduction boundary](repro/README.md#accepted-proof-checkpoint-through-round-47).

Round 48 refutes a universal ordered pointwise inequality for the retained
horizontal summands: at its exact polygon triple, the two products are
`5,034,400 > 4,854,600`. A separate theorem checks that the corresponding actual
constant-right polynomial has raw coefficients `31,4530,343070` and positive
horizontal margin `9,885,730`. Thus this summand separator does not refute the
original conjecture. A third, abstract theorem proves a separable midpoint
product inequality for two integer sequences that each already satisfy
nonnegativity, adjacent log-concavity and interval positive support. It does not
certify those hypotheses for actual Markov coefficients or prove a convolution
theorem. No general log-concavity region or root/residual discharge is added.
See the [exact round-48 statements and reproduction boundary](repro/README.md#accepted-proof-checkpoint-through-round-48).

Round 49 gives a uniform actual specialization of the round-48 midpoint
mechanism: the concrete constant-right summand weights satisfy the pointwise
antidiagonal comparison for every `n >= 1`, with the original three polygon
premises and both summand-index bounds retained. A second admission constructs
finite integer-indexed encodings of those exact weights and proves their
`Compatible` property for every natural coordinate pair, without polygon
premises. Their nonnegativity and compatibility are proved, rather than supplied
by the caller. Neither admission exports a mass consumer or raw-coefficient
log-concavity composition; constant-right raw antidiagonal log-concavity was
already admitted earlier. No arbitrary-path result or root discharge is added.
See the [exact round-49 statements and reproduction boundary](repro/README.md#accepted-proof-checkpoint-through-round-49).

The [canonical accepted checkpoint](evidence/accepted-checkpoint-20261020.tar.gz)
preserves original proof sources, checked receipts, dependency pins and separately
bound exported declarations. Its top-level `MANIFEST.json` identifies the latest
accepted registry and checked proposition DAG through `current_checkpoint`;
earlier snapshot payloads retain their original bytes and provenance. The V3 and
older campaign results below have their own dated scope.

## Blended strategy V3

The latest fresh Lean verification covers every polynomial in the numerator-one
branch, in all three coefficient directions and at every admissible triple.
The general Markov conjecture remains open. See the
[exact result and current comparison status](STRATEGY_V3_RELEASE.md#fresh-verification-of-the-numerator-one-family);
the older campaign results below remain historical.

The combined harness keeps ordinary theorem development as its default. The
researcher can also investigate a consequential uncertainty, change a
representation, or test a research strategy. Typed interfaces and checked
gluing/transport laws support reuse. Matched continuation trials can return
researcher-discovered facts to the main run through fresh, paid proof checks,
including facts from a strategy that was not selected. Outcomes can change the
next actual request. Complexity and supported proof-route descriptions remain
one-way audit observations; they do not select actions or reward theorem counts.

Separate external Codex invocations using `gpt-6.1-sol` with high reasoning
constructed V3. Independent reviews and real Lean acceptance checks distinguish
source inspection, compilation, kernel replay, premise inspection, composition
and autonomous strategy execution. See the [V3 acceptance and comparison record](STRATEGY_V3_RELEASE.md)
for exact versions, outcomes and limits. Neutral fixture proofs are known
integration examples, not Markov discoveries. Concrete whole-host continuation,
refinement and certified installation obligations D1/D2/D3 remain open.

The user authorized a fresh Markov comparison after acceptance testing. Both
arms start with identical clean definitions, dependency pins, model and upper
allowances, without inherited campaign proofs or agendas. Exploitation uses a
revisable agenda; the combined arm also has optional exploration and tested
strategy reassessment. Report observed mathematical scope, actual checked reuse,
strategy decisions and costs; one sequential pair does not establish causal
superiority. The supervising session supplies no mathematical proof strategy.

The [method-learning extension](docs/METHOD_LEARNING.md) adds a separate test of
acquired mathematical methods. It commits predictions before development, checks
them in the predecessor's mathematical context, and compares that predecessor
with an additive method extension on disjoint pretrial challenges. Repeated
matched trials, actual declaration use, retained applications, and measured costs
feed the next research decision. The tests below verify the implementation;
they do not establish improved research performance or resolve an open conjecture.

The original campaign is stopped at worker 209. Research-status material below
is historical. The [V2 release](STRATEGY_V2_RELEASE.md) and its dated evidence
remain preserved; its test counts are not relabeled as V3 runs.

**Research status, through closed worker 188 (17 October 2026):** the Agoh
exercise is complete. For Markov polynomials, every numerator-two source has
all three raw-coefficient log-concavity directions at all natural indices.
Every numerator-three source has horizontal log-concavity throughout the
lower half-plane and in upper rows satisfying the explicit linear bound,
including zeros. Earlier rows and additional strict column regions are also
proved, including the single upper-row triple at columns 4, 5 and 6 under
its stated depth conditions. **Full Conjecture 6.3 remains open.** See the
dated [research status and exact remaining scope](RESEARCH_STATUS.md) for the
precise domains, residual obligations and validation limits.

## The three ideas behind the name and architecture

| Idea | What is present here | Boundary |
| --- | --- | --- |
| **Gödel machine** | A checked Lean model compares a guarded engine change with the entire incumbent continuation, including later searches and installations. | This does not certify arbitrary Python, LLM or operating-system edits. The live research controller is experimental. |
| **Kolmogorov perspective** | Description, dependency and reuse evidence can be audited separately from mathematical success. | True Kolmogorov complexity is uncomputable. Complexity is audit-only: no curiosity reward, action-selection score or theorem-count objective. |
| **Gluing / cofibrant construction** | Lean proves a pushout universal property for types, a concrete glued-state equivalence, and conditional conservative attachment/transport theorems. | No model category, cofibration structure or automatic conservative linker for dependent Lean modules is implemented. |

Read [Gödel machines, complexity and the actual research loop](docs/GKM.md) and
[gluing: mathematics, witnesses and implementation limits](docs/GLUING.md).
These pages separate proved interfaces from the broader design vocabulary.

```mermaid
flowchart LR
    C[Fixed problem contract] --> P[LLM researcher]
    H[Retained observations and failures] --> P
    P --> T[Literature, experiments, representations, Lean]
    T --> H
    T --> V[Proof checks and scope review]
    V --> H
    V --> R[Exact root check and independent source audit]
    R --> D[Resolution only if both pass]
```

The proposer has general research actions within its granted tools and resource
limits. The supervisor supplies the problem and reviews evidence, rather than
supplying a proof recipe. Ordinary exploration does not require a proof that each
next action is optimal. A theorem about a mathematical claim, a proof of a model
switch, and permission to edit the host controller are three different things.

## Reading the repository

- [Current research scope](RESEARCH_STATUS.md), with exact source links and
  evidence limits; [Agoh account](docs/round2/AGOH.md) for the completed exercise.
- [Construction mathematics](docs/CONSTRUCTION_MATHEMATICS.md) for the precise
  continuation theorem and counterexamples to missing assumptions.
- [Controller](docs/CONTROLLER.md) for live transport, durable recovery, resource
  accounting and the independent completion boundary.
- [Original construction checkpoint](docs/CONSTRUCTION.md),
  [initial Markov account](docs/round2/MARKOV.md) and
  [attempt log](docs/ATTEMPTS.md) for historical stages. Their dated status
  statements are not the current frontier.
- [Checkpoint](RESUME.json), `research/` sources, `evidence/` receipts and
  controller-retained worker records for provenance. A file's existence or a
  worker's successful exit does not alone establish mathematical acceptance.

Use the [portable reproduction and recovery tools](repro/README.md) to create a
separate workspace with exact source and dependency pins. Fresh construction,
Agoh and initial Markov compilation and kernel replay have passed using the
existing pinned dependencies. A cold dependency bootstrap and the whole later
campaign have not been rebuilt by that check. The historical wrappers and their
environment-specific paths remain preserved.

Sources, scripts, inputs, dependency pins and recovery manifests stay in Git.
The historical optional compilation-cache batch is described by its unchanged
[release checksum manifest](repro/cache-2026-10-17.json). Its five assets are retired
from supported recovery; use the portable source bootstrap with upstream dependency
caches or a source build instead. The retirement policy rejects that legacy download
before network access or destination writes; it does not itself attest remote deletion.
The November 2026 cleanup removes generated workspaces, compiled evidence and
packed snapshots from the current tree while preserving the published Git
history. Ordinary `.olean` and `.lake` build caches remain untracked. Historical
binary evidence can be recovered from its original commit; see the
[source checkout guide](docs/CLEAN_CHECKOUT.md).

## Public evidence provenance

The [public repository](https://github.com/sashakolpakov/math_gkm) exports a
filtered history: one expired publisher-PDF URL query was removed from a
historical worker58 trace. The original local history is retained. Historical
audit hashes identify those original local records; the redacted trace is a
derivative record, not hash-identical evidence. No Lean source was changed by
this filtering, and it adds no mathematical or verification claim.

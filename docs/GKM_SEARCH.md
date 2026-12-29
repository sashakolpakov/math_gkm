# Reuse-first Lean search

The exploration arm can follow the zero-seed ARC GKM v3 producer in
`~/gkm/arc/crack_lab/releases/arc_agi3_gkm_v3_182/producer_source/PROTOCOL.md`.
There is no runtime dependency on the ARC repository. The same search code
works for different versioned problem contracts. The baseline and older
profiles retain their previous search policy.

## Exercise the loop without a model

Use the configured macOS host with the pinned Lean 4.32.2 toolchain, Python
at `/opt/homebrew/bin/python3`, and process monitoring available. The neutral
fixture uses Lean core. It works without a Mathlib checkout. Start in the repo
root with a fresh study path.

```sh
study=.scratch/gkm-fixture
python3 -m machinery.study freeze --study "$study" \
  --contract contracts/harness-fixture.json --config studies/gkm-fixture.json
python3 -m machinery.study run --study "$study" --arm exploration
python3 -m machinery.study_observer --study "$study"
```

The toy problem states that every natural number equals itself. The first
worker submits a reduction with one premise. The second supplies a standalone
lemma for arbitrary types and omits both the discharge and the composition.
The controller must specialize it to natural numbers. Inspect
`arms/exploration/rounds/0001/gkm.json` under the study. Expect two automatic
checks with nonempty receipt hashes, one for `fixture-leaf` and one for
`root`. Their fresh compilation, kernel replay and declaration inspection
records are under `rounds/0001/reuse/`. The resulting library proof is a
candidate for completion. Fixture transport can never set `resolution`.

To check scheduling, recovery, provenance and accounting without hosted calls,
run the following in a source checkout.

```sh
python3 -B -S -m unittest tests.test_study_gkm tests.test_gkm_workspace \
  tests.test_gkm_growth tests.test_core_fixture
```

The full end-to-end test is `python3 -B -S -m unittest tests.test_gkm_replay`.
It runs the two-round fixture, checks the proof dependencies, and prints the
retained study directory. To compare against the same scripted submissions,
run the baseline arm in that fixture study. It receives the same reduction
and general lemma without the automatic checks.

## Run a fresh Gaussian study

The live profile needs the pinned Lake packages and compiled dependencies,
the existing independent review and supervisor-owned authorization for the
exact contract and current implementation, and the deployment preflight.
See [the clean checkout notes](CLEAN_CHECKOUT.md) and
[deployment checks](DEPLOYMENT_PREFLIGHT.md). A frozen study binds its source
version. Never copy old authorization or journals into a new study.
Freezing a live study runs infrastructure checks. Running it launches paid
model calls.

```sh
study=.scratch/gaussian-gkm
python3 -m machinery.study freeze --study "$study" \
  --contract contracts/gaussian-quotient-goal.json --config studies/gkm-sol.json
python3 -m machinery.study run --study "$study" --arm exploration
python3 -m machinery.study status --study "$study"
```

On a slow host the four neutral deployment controls can exhaust the default
1,800-second setup budget together. If needed, pass `--setup-seconds 7200`
to `study freeze` for a **fresh** live study. Each control still has at
most 1,800 seconds, or the time left on the shared setup clock if shorter.
The startup and isolation probes keep their five-second limits. The
deployment receipt binds both limits. Research rounds, role call limits,
proof validation budgets and the required positive and negative controls
stay the same. The standalone `machinery.study_deployment` command accepts
the same option, with `--seconds` as its per-control cap.

This profile funds twelve rounds with separate proposer and researcher roles,
the concept driver, and independent reviews. It fixes the producer policy and
uses no private task suite. No method-transfer or paired performance conclusion
follows. Archived proofs and solver state are excluded. The general quotient
positivity target still requires the exact original quantifiers and premises.

The historical serial catalogue checker under `.bootstrap/` is absent from
the clean source distribution. The snapshot routing seal can therefore
report `reusable: false`. Neither profile here requires that optional cache
or a private evaluation suite. All proof applications still run the ordinary
independent kernel checker. Separate held-out catalogues need the qualified
checker before those evaluations can run.

## What drives the next call

* The frontier starts at the contract root. Follow the earliest retained
  reduction in premise order to the first unproved leaf. All alternative
  checked routes remain eligible for composition. A new reduction can change
  the next target without proving it or making it easier.
* After each completed researcher call, before further invention, try closed
  routes and matching admitted claims, then try specializing retained theorems
  at the current target. The first passing proof for a node stays in the DAG.
  Recompute after each admission, including during the last round. Failed
  applications leave the draft tree unchanged. The same automatic application
  is attempted once per exact candidate and parent receipts. A researcher can
  still propose a revised term.
* Set `gkm_reuse_checks` to 1 through 8 to enable the loop. The profiles above
  reserve two extra validation slots per round. Each attempted application
  goes through the normal charged knowledge path with exact target constants,
  dependency checks, and finished receipts. This leaves the worker's ordinary
  submission allowance intact. A failed check makes no mathematical claim.
* Only completed, valid, same-goal rounds without operational failures advance
  the retry count. The working source index, goal, recent attempt records and
  available researcher time go to both roles. Start each new target with
  the seed and admitted sources. Reset to those sources after five clean
  retries and on each odd retry thereafter. An incomplete round also triggers
  a reset. Warm starts verify the previous snapshot. Old drafts remain recoverable through
  `history/manifests/wip-NNNN.json` and `history/objects/`. Scratch and build
  directories are moved aside on resets. These resets preserve research
  history and concept commitments. They do not erase the model's access to
  its own historical evidence.
* The ARC ladder is capped at the math deployment's 1800 seconds per call.
  The live researcher gets 15, 20, 25, then 30 minutes. Lower frozen or
  request-program caps still apply. Reasoning stays high. The separate
  read-only planner retains its own frozen cap.
* `python3 -m machinery.study_observer --study "$study"` writes
  `audit/gkm-growth/exploration.json`. It sums positive net UTF-8 byte growth
  per Lean file against both the previous admitted tree and actual worker
  input, distinguishing drafts from admissions. It also records prior exports
  observed in the checked dependency closure. These measurements have no
  decision channel into selection, time allocation or checking.

## Completion

A checked library export in `arms.exploration.root_candidate` still needs a
completion submission naming the module, declaration, kind and a correspondence
file. For a live submission that passes exact root replay, the controller
preserves the workspace and pauses at `awaiting_independent_correspondence`.
The arm's `pending_correspondence` gives the exact claim and bundle hash.
Use the existing independent audit path with that claim object and the review
for that same bundle.

```sh
python3 -m machinery.study_completion --study "$study" --arm exploration \
  --claim claim.json --audit independent-audit.json
```

An ordinary restart respects the pause. Explicitly running with `--resume`
defers the pending review and permits further research. The original snapshot
and claim remain on disk. Further edits can require fresh verification.

# Prefix heights for every generated word

[WordHeight.lean](WordHeight.lean) imports the pinned
[MathGKM.Markov](../../../MathGKM/Markov.lean) module directly.
It proves `MathGKM.Markov.Retry.fullWord_height` for every list of Boolean
turns. In `fullWord`, false denotes A and true denotes C. The endpoint
words start as A and AC. Each turn replaces the appropriate endpoint
by their ordered concatenation, matching the updates to the indices in
`advance`. The full word is the ordered concatenation at the final frame.

For its middle label (a,b), put m=a+b. The word has length m and contains
a letters C. If c counts the C letters in the first j positions, then

    m c ≤ a j < m (c+1)    for all 0 ≤ j ≤ m.

These are the integer height bounds in [the entropy argument](../independent/entropy.md).
The proof maintains the determinant of the endpoint labels and applies
two separate inequalities to prefixes ending before and after the join.
It uses no earlier campaign proofs. The statement concerns the path and
its indices only. The polynomial transfer identity, entropy estimate,
Fourier comparisons and coefficient inequalities require further proof.

## Replay

Run these commands at the repository root with the pinned Lean and
Mathlib dependency already installed. The copied source has the module
name `MathGKM.WordHeight`, so [AtFloor.lean](../AtFloor.lean) can import
it. All outputs below are confined to a fresh scratch directory.

```sh
set -eu
mkdir -p "$PWD/.scratch/markov-lean-proof"
build=$(mktemp -d "$PWD/.scratch/markov-lean-proof/replay.XXXXXXXX")
src=research/markov-retry-20261228
mkdir -p "$build/MathGKM"
lake env lean -o "$build/MathGKM/Markov.olean" MathGKM/Markov.lean
cp "$src/formal/WordHeight.lean" "$build/MathGKM/WordHeight.lean"
export LEAN_PATH="$build${LEAN_PATH:+:$LEAN_PATH}"
lake env lean -R "$build" -o "$build/MathGKM/WordHeight.olean" "$build/MathGKM/WordHeight.lean"
lake env lean "$src/AtFloor.lean"
```

The module compiled against the original `MathGKM.Markov` with the
repository's Lean 4.32.2 toolchain. The `#print axioms` query for
`fullWord_height` reported only `propext`, `Classical.choice` and
`Quot.sound`. This records a Lean compilation, with no separate
kernel replay claimed here.

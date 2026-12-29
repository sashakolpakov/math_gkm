import MathGKM.WordHeight

/-! Relate the height calculation to the exact pinned root. The coefficient
inequalities for the middle labels still require a proof. -/

namespace MathGKM.Markov.Retry

def HeightBounds (path : List Bool) : Prop :=
  let a := (frame path).mid.a
  let m := a + (frame path).mid.b
  let w := fullWord path
  w.length = m ∧ w.count true = a ∧ ∀ j : ℕ, j ≤ m →
    m * ((w.take j).count true) ≤ a * j ∧ a * j < m * ((w.take j).count true + 1)

def FloorWord (path : List Bool) : Prop :=
  let a := (frame path).mid.a
  let m := a + (frame path).mid.b
  let w := fullWord path
  w.length = m ∧ w.count true = a ∧ ∀ j : ℕ, j ≤ m →
    (w.take j).count true = a * j / m

theorem floor_of_bounds {path : List Bool} (h : HeightBounds path) :
    FloorWord path := by
  refine ⟨h.1, h.2.1, ?_⟩
  intro j hj
  obtain ⟨lo, hi⟩ := h.2.2 j hj
  rw [Nat.mul_comm] at lo
  rw [Nat.mul_comm _ (_ + 1)] at hi
  exact (Nat.div_eq_of_lt_le lo hi).symm

def MiddleLC : Prop :=
  ∀ path : List Bool, FloorWord path →
    let m := (frame path).mid
    WeakLC m.a m.b m.p

theorem short_label (a b : ℕ) (p : BiPoly) (h : a + b ≤ 2) :
    WeakLC a b p := by
  unfold WeakLC
  refine ⟨?_, ?_, ?_⟩ <;> intro i j h₀ h₁ h₂ <;>
    simp only [InPolygon] at h₀ h₁ h₂ <;> omega

theorem assemble (h : (∀ path, HeightBounds path) ∧ MiddleLC) : Conjecture63 :=
  ⟨short_label 0 1 1 (by decide), short_label 1 1 (U+V) (by decide),
    fun path => h.2 path (floor_of_bounds (h.1 path))⟩

theorem to_floor_word (path : List Bool) : FloorWord path :=
  floor_of_bounds (fullWord_height path)

theorem exact_reduction : Conjecture63 ↔ MiddleLC :=
  ⟨fun h path _ => h.2.2 path, fun h => assemble ⟨fullWord_height, h⟩⟩

#print axioms to_floor_word
#print axioms exact_reduction

end MathGKM.Markov.Retry

import MathGKM.Markov

/-! The full A,C word associated to the pinned path. Here false is A, true is C.
The two inequalities of fullWord_height express 0 ≤ a*j - m*c_j < m without
truncated subtraction. -/
namespace MathGKM.Markov.Retry

def wordStep (w : List Bool × List Bool) (right : Bool) : List Bool × List Bool :=
  if right then (w.1 ++ w.2, w.2) else (w.1, w.1 ++ w.2)

def fullWord (path : List Bool) : List Bool :=
  let w := path.foldl wordStep ([false], [false, true])
  w.1 ++ w.2

private structure Good (a m : ℕ) (w : List Bool) : Prop where
  pos : 0 < m
  len : w.length = m
  cnt : w.count true = a
  bounds : ∀ j : ℕ, j ≤ m →
    m * ((w.take j).count true) ≤ a * j ∧
    a * j < m * ((w.take j).count true + 1)

private theorem inLeft {a b m n c j : ℕ}
    (hm : 0 < m) (hn : 0 < n) (h : b*m = a*n + 1)
    (hj : j ≤ m) (hl : m*c ≤ a*j) (hu : a*j < m*(c+1)) :
    (m+n)*c ≤ (a+b)*j ∧ (a+b)*j < (m+n)*(c+1) := by
  have hd := congrArg (fun k : ℕ => k * j) h
  constructor
  · apply Nat.le_of_mul_le_mul_left _ hm
    linarith only [hd, Nat.mul_le_mul_left (m+n) hl, Nat.zero_le j]
  · apply Nat.lt_of_mul_lt_mul_left (a := m)
    linarith only [hd, Nat.mul_le_mul_left (m+n) (Nat.succ_le_of_lt hu), hj, hn]

private theorem inRight {a b m n c j : ℕ}
    (hm : 0 < m) (hn : 0 < n) (h : b*m = a*n + 1)
    (hj : j ≤ n) (hl : n*c ≤ b*j) (hu : b*j < n*(c+1)) :
    (m+n)*(a+c) ≤ (a+b)*(m+j) ∧ (a+b)*(m+j) < (m+n)*(a+c+1) := by
  have hd := congrArg (fun k : ℕ => k * j) h
  have he := congrArg (fun k : ℕ => k * n) h
  constructor
  · apply Nat.le_of_mul_le_mul_left _ hn
    linarith only [hd, he, Nat.mul_le_mul_left (m+n) hl, hj]
  · apply Nat.lt_of_mul_lt_mul_left (a := n)
    linarith only [hd, he, Nat.mul_le_mul_left (m+n) (Nat.succ_le_of_lt hu),
      Nat.zero_le j, hm]

private theorem joinGood {a b m n : ℕ} {u v : List Bool}
    (l : Good a m u) (r : Good b n v) (h : b*m = a*n + 1) :
    Good (a+b) (m+n) (u ++ v) := by
  refine ⟨Nat.add_pos_left l.pos _, ?_, ?_, ?_⟩
  · rw [List.length_append, l.len, r.len]
  · rw [List.count_append, l.cnt, r.cnt]
  · intro j hj
    by_cases hjm : j ≤ m
    · rw [List.take_append_of_le_length (l.len.symm ▸ hjm : j ≤ u.length)]
      exact inLeft l.pos r.pos h hjm (l.bounds j hjm).1 (l.bounds j hjm).2
    · have hjn : j - m ≤ n := by omega
      have ht : (u ++ v).take j = u ++ v.take (j - m) := by
        rw [List.take_append, List.take_of_length_le (show u.length ≤ j by rw [l.len]; omega),
          l.len]
      rw [ht, List.count_append, l.cnt]
      have hr := inRight l.pos r.pos h hjn (r.bounds _ hjn).1 (r.bounds _ hjn).2
      rwa [Nat.add_sub_of_le (by omega : m ≤ j)] at hr

private structure Aligned (f : Frame) (w : List Bool × List Bool) : Prop where
  lo : Good f.lo.a (f.lo.a + f.lo.b) w.1
  hi : Good f.hi.a (f.hi.a + f.hi.b) w.2
  det : f.hi.a * (f.lo.a + f.lo.b) = f.lo.a * (f.hi.a + f.hi.b) + 1
  ma : f.mid.a = f.lo.a + f.hi.a
  mb : f.mid.b = f.lo.b + f.hi.b

private theorem Aligned.mid {f : Frame} {w : List Bool × List Bool} (h : Aligned f w) :
    Good f.mid.a (f.mid.a + f.mid.b) (w.1 ++ w.2) := by
  rw [h.ma, h.mb, add_add_add_comm]
  exact joinGood h.lo h.hi h.det

private theorem stepAligned {f : Frame} {w : List Bool × List Bool} (h : Aligned f w)
    (d : Bool) : Aligned (advance f d) (wordStep w d) := by
  cases d
  · refine ⟨h.lo, h.mid, ?_, rfl, rfl⟩
    change f.mid.a * (f.lo.a + f.lo.b) = f.lo.a * (f.mid.a + f.mid.b) + 1
    rw [h.ma, h.mb]
    linarith only [h.det]
  · refine ⟨h.mid, h.hi, ?_, rfl, rfl⟩
    change f.hi.a * (f.mid.a + f.mid.b) = f.mid.a * (f.hi.a + f.hi.b) + 1
    rw [h.ma, h.mb]
    linarith only [h.det]

private theorem allAligned (path : List Bool) {f : Frame} {w : List Bool × List Bool}
    (h : Aligned f w) : Aligned (path.foldl advance f) (path.foldl wordStep w) := by
  induction path generalizing f w with
  | nil => exact h
  | cons d p ih => exact ih (stepAligned h d)

private theorem startAligned : Aligned initial ([false], [false, true]) := by
  refine ⟨?_, ?_, rfl, rfl, rfl⟩
  · change Good 0 1 [false]
    refine ⟨by decide, rfl, rfl, ?_⟩
    intro j hj
    interval_cases j <;> decide
  · change Good 1 2 [false, true]
    refine ⟨by decide, rfl, rfl, ?_⟩
    intro j hj
    interval_cases j <;> decide

theorem fullWord_height (path : List Bool) :
    let a := (frame path).mid.a
    let m := a + (frame path).mid.b
    let w := fullWord path
    w.length = m ∧ w.count true = a ∧
      ∀ j : ℕ, j ≤ m → m * ((w.take j).count true) ≤ a * j ∧
        a * j < m * ((w.take j).count true + 1) := by
  have h := (allAligned path startAligned).mid
  exact ⟨h.len, h.cnt, h.bounds⟩

#print axioms fullWord_height
end MathGKM.Markov.Retry

import MathGKM.Markov
namespace MathGKM.Markov.V2R02Final
open MathGKM.Markov

def defect (p0 p1 p2 : ℤ) : ℤ := p1^2-p0*p2
def mixed (x0 x1 x2 y0 y1 y2 : ℤ) : ℤ := 2*x1*y1-x0*y2-y0*x2

theorem defect_sub (x0 x1 x2 y0 y1 y2 : ℤ) :
    defect (x0-y0) (x1-y1) (x2-y2) =
      defect x0 x1 x2 + defect y0 y1 y2 - mixed x0 x1 x2 y0 y1 y2 := by
  unfold defect mixed
  ring

theorem endpoints : WeakLC 0 1 1 ∧ WeakLC 1 1 (U+V) := by
  constructor <;> unfold WeakLC InPolygon <;>
    constructor
  all_goals try constructor
  all_goals intro i j h0 h1 h2
  all_goals omega

#print axioms defect_sub
#print axioms endpoints
end MathGKM.Markov.V2R02Final

namespace MathGKM.Markov.V2R02Final
open MathGKM.Markov

def size (l : Label) : ℕ := l.a + l.b

def FrameArithmetic (f : Frame) : Prop :=
  0 < size f.lo ∧ 0 < size f.mid ∧ 0 < size f.hi ∧
  size f.mid = size f.lo + size f.hi

theorem initial_arithmetic : FrameArithmetic initial := by
  norm_num [FrameArithmetic, size, initial]

theorem advance_arithmetic (f : Frame) (t : Bool) (h : FrameArithmetic f) :
    FrameArithmetic (advance f t) := by
  rcases h with ⟨hl, hm, hh, he⟩
  cases t <;> simp only [advance, Bool.false_eq_true, if_false, if_true]
  all_goals dsimp [FrameArithmetic, size] at *
  all_goals omega

theorem reachable_arithmetic (path : List Bool) : FrameArithmetic (frame path) := by
  induction path using List.reverseRecOn with
  | nil => exact initial_arithmetic
  | append_singleton path t ih =>
    simpa [frame, List.foldl_append] using advance_arithmetic (frame path) t ih

/-- The shifted subtraction term has a strictly lower proposed support bound
in each branch, provided the opposite label has support at its proposed bound. -/
theorem subtraction_degree_gaps (path : List Bool) :
    size (frame path).lo + (size (frame path).hi - 1) <
      size (frame path).lo + size (frame path).mid - 1 ∧
    size (frame path).hi + (size (frame path).lo - 1) <
      size (frame path).mid + size (frame path).hi - 1 := by
  have h := reachable_arithmetic path
  rcases h with ⟨hl, hm, hh, he⟩
  omega

#print axioms reachable_arithmetic
#print axioms subtraction_degree_gaps
end MathGKM.Markov.V2R02Final

namespace MathGKM.Markov.V2R02Final
open MathGKM.Markov

/-- Source-exact compensation witness: the stronger mixed margin is negative,
while the original vertical inequality has positive defect. -/
theorem compensation_witness :
    let f := frame [false]
    let R := (frame [false,false]).mid
    let X := S*f.lo.p*f.mid.p
    let Y := U^f.lo.a*V^f.lo.b*f.hi.p
    R.a = 1 ∧ R.b = 4 ∧
    InPolygon R.a R.b 1 1 ∧ InPolygon R.a R.b 1 2 ∧ InPolygon R.a R.b 1 3 ∧
    coeff R.p 1 1 = 2 ∧ coeff R.p 1 2 = 3 ∧ coeff R.p 1 3 = 4 ∧
    coeff X 1 1 = 3 ∧ coeff X 1 2 = 5 ∧ coeff X 1 3 = 4 ∧
    coeff Y 1 1 = 1 ∧ coeff Y 1 2 = 2 ∧ coeff Y 1 3 = 0 := by
  norm_num [frame, advance, initial, InPolygon, S, U, V, coeff,
    pow_succ, Polynomial.coeff_mul, Finset.Nat.antidiagonal_succ,
    Finset.Nat.antidiagonal_zero] <;>
    norm_num [Polynomial.coeff_one, Polynomial.coeff_X, Polynomial.coeff_zero, Polynomial.coeff_C]

def Boundary (l : Label) : Prop :=
  (∀ i j, size l - 1 < i+j → coeff l.p i j = 0) ∧
  (∀ i j, i+j = size l - 1 → coeff l.p i j = (Nat.choose (size l - 1) i : ℤ))

def FrameBoundary (f : Frame) : Prop := Boundary f.lo ∧ Boundary f.mid ∧ Boundary f.hi

theorem monomial_coeff (a b i j : ℕ) :
    coeff (U^a*V^b) i j = if i=a ∧ j=b then 1 else 0 := by
  have hv : V^b = Polynomial.C ((Polynomial.X : Polynomial ℤ)^b) := by
    simp only [V, map_pow]
  change (((Polynomial.X : BiPoly)^a * V^b).coeff i).coeff j = _
  rw [hv, Polynomial.coeff_mul_C, Polynomial.coeff_X_pow]
  by_cases hi : i=a
  · simp only [hi, if_pos rfl, one_mul, Polynomial.coeff_X_pow]
    simp [hi]
  · simp only [if_neg hi, zero_mul, Polynomial.coeff_zero]
    simp [hi]

theorem initial_boundary : FrameBoundary initial := by
  have hmid : initial.mid.p = U^2*V^0 + 2*(U^1*V^1) + U^0*V^2 + U^1*V^0 := by
    dsimp [initial]
    ring
  have cmid (i j : ℕ) : coeff initial.mid.p i j =
      (if i=2 ∧ j=0 then 1 else 0) + 2*(if i=1 ∧ j=1 then 1 else 0) +
      (if i=0 ∧ j=2 then 1 else 0) + (if i=1 ∧ j=0 then 1 else 0) := by
    rw [hmid]
    simp only [coeff, Polynomial.coeff_add, Polynomial.coeff_ofNat_mul]
    change coeff (U^2*V^0) i j + 2*coeff (U^1*V^1) i j +
      coeff (U^0*V^2) i j + coeff (U^1*V^0) i j = _
    rw [monomial_coeff, monomial_coeff, monomial_coeff, monomial_coeff]
  have clo (i j : ℕ) : coeff initial.lo.p i j = if i=0 ∧ j=0 then 1 else 0 := by
    simpa only [initial, pow_zero, mul_one] using monomial_coeff 0 0 i j
  have chi (i j : ℕ) : coeff initial.hi.p i j =
      (if i=1 ∧ j=0 then 1 else 0) + (if i=0 ∧ j=1 then 1 else 0) := by
    change coeff (U+V) i j = _
    have hp : U+V = U^1*V^0+U^0*V^1 := by simp
    rw [hp]
    simp only [coeff, Polynomial.coeff_add]
    change coeff (U^1*V^0) i j + coeff (U^0*V^1) i j = _
    rw [monomial_coeff, monomial_coeff]
  change ((∀ i j, 0 < i + j → coeff initial.lo.p i j = 0) ∧
    (∀ i j, i+j=0 → coeff initial.lo.p i j = (Nat.choose 0 i : ℤ))) ∧
    ((∀ i j, 2 < i + j → coeff initial.mid.p i j = 0) ∧
    (∀ i j, i+j=2 → coeff initial.mid.p i j = (Nat.choose 2 i : ℤ))) ∧
    ((∀ i j, 1 < i + j → coeff initial.hi.p i j = 0) ∧
    (∀ i j, i+j=1 → coeff initial.hi.p i j = (Nat.choose 1 i : ℤ)))
  constructor
  · constructor
    · intro i j h; rw [clo]; split_ifs <;> omega
    · intro i j h
      have hi : i=0 := by omega
      have hj : j=0 := by omega
      subst i; subst j; rw [clo]; norm_num
  constructor
  · constructor
    · intro i j h; rw [cmid]; split_ifs <;> omega
    · intro i j h
      have hi : i≤2 := by omega
      have hj : j≤2 := by omega
      rw [cmid]
      interval_cases i <;> interval_cases j <;> norm_num at *
  · constructor
    · intro i j h; rw [chi]; split_ifs <;> omega
    · intro i j h
      have hi : i≤1 := by omega
      have hj : j≤1 := by omega
      rw [chi]
      interval_cases i <;> interval_cases j <;> norm_num at *

#print axioms compensation_witness
#print axioms initial_boundary
end MathGKM.Markov.V2R02Final

namespace MathGKM.Markov.V2R02Final
open MathGKM.Markov

def Supported (P : BiPoly) (n : ℕ) : Prop := ∀ i j, n < i+j → coeff P i j = 0

theorem coeff_mul_bi (P Q : BiPoly) (i j : ℕ) :
    coeff (P*Q) i j = ∑ k ∈ Finset.HasAntidiagonal.antidiagonal i, ∑ l ∈ Finset.HasAntidiagonal.antidiagonal j,
      coeff P k.1 l.1 * coeff Q k.2 l.2 := by
  simp [coeff, Polynomial.coeff_mul, Polynomial.coeff_sum]

theorem supported_mul (P Q : BiPoly) (n m : ℕ)
    (hp : Supported P n) (hq : Supported Q m) : Supported (P*Q) (n+m) := by
  intro i j hij
  rw [coeff_mul_bi]
  apply Finset.sum_eq_zero
  intro k hk
  apply Finset.sum_eq_zero
  intro l hl
  have hk' := Finset.HasAntidiagonal.mem_antidiagonal.mp hk
  have hl' := Finset.HasAntidiagonal.mem_antidiagonal.mp hl
  by_cases h : n < k.1+l.1
  · rw [hp _ _ h, zero_mul]
  · rw [hq _ _ (by omega), mul_zero]

theorem supported_add (P Q : BiPoly) (n : ℕ)
    (hp : Supported P n) (hq : Supported Q n) : Supported (P+Q) n := by
  intro i j h
  change ((P+Q).coeff i).coeff j = 0
  simp only [Polynomial.coeff_add]
  change coeff P i j + coeff Q i j = 0
  rw [hp _ _ h, hq _ _ h, add_zero]

theorem supported_sub (P Q : BiPoly) (n : ℕ)
    (hp : Supported P n) (hq : Supported Q n) : Supported (P-Q) n := by
  intro i j h
  change ((P-Q).coeff i).coeff j = 0
  simp only [Polynomial.coeff_sub]
  change coeff P i j - coeff Q i j = 0
  rw [hp _ _ h, hq _ _ h, sub_self]

theorem supported_mono (P : BiPoly) (n m : ℕ) (hp : Supported P n) (h : n ≤ m) :
    Supported P m := by
  intro i j hij
  exact hp i j (by omega)

theorem supported_monomial (a b : ℕ) : Supported (U^a*V^b) (a+b) := by
  intro i j h
  rw [monomial_coeff]
  split_ifs with he
  · omega
  · rfl

theorem supported_S : Supported S 1 := by
  intro i j h
  simp only [coeff, S, U, V, Polynomial.coeff_add, Polynomial.coeff_X, Polynomial.coeff_C, Polynomial.coeff_one, Polynomial.coeff_zero]
  split_ifs <;> simp_all only [Polynomial.coeff_add, Polynomial.coeff_X, Polynomial.coeff_C, Polynomial.coeff_one, Polynomial.coeff_zero]
  all_goals (try split_ifs) <;> omega

def FrameSupport (f : Frame) : Prop :=
  Supported f.lo.p (size f.lo-1) ∧ Supported f.mid.p (size f.mid-1) ∧
    Supported f.hi.p (size f.hi-1)

theorem initial_support : FrameSupport initial :=
  ⟨initial_boundary.1.1, initial_boundary.2.1.1, initial_boundary.2.2.1⟩

theorem advance_support (f : Frame) (t : Bool)
    (ha : FrameArithmetic f) (hs : FrameSupport f) : FrameSupport (advance f t) := by
  rcases ha with ⟨hla, hma, hha, he⟩
  rcases hs with ⟨hl, hm, hh⟩
  cases t
  · simp only [advance, Bool.false_eq_true, if_false]
    refine ⟨hl, ?_, hm⟩
    have prod := supported_mul _ _ _ _ (supported_mul _ _ _ _ supported_S hl) hm
    have sub := supported_mul _ _ _ _ (supported_monomial f.lo.a f.lo.b) hh
    have hn : size (⟨f.lo.a+f.mid.a, f.lo.b+f.mid.b,
        S*f.lo.p*f.mid.p-U^f.lo.a*V^f.lo.b*f.hi.p⟩ : Label)-1 =
        (1+(size f.lo-1))+(size f.mid-1) := by dsimp [size] at *; omega
    rw [hn]
    exact supported_sub _ _ _ prod (supported_mono _ _ _ sub (by dsimp [size] at *; omega))
  · simp only [advance, if_true]
    refine ⟨hm, ?_, hh⟩
    have prod := supported_mul _ _ _ _ (supported_mul _ _ _ _ supported_S hh) hm
    have sub := supported_mul _ _ _ _ (supported_monomial f.hi.a f.hi.b) hl
    have hn : size (⟨f.mid.a+f.hi.a, f.mid.b+f.hi.b,
        S*f.hi.p*f.mid.p-U^f.hi.a*V^f.hi.b*f.lo.p⟩ : Label)-1 =
        (1+(size f.hi-1))+(size f.mid-1) := by dsimp [size] at *; omega
    rw [hn]
    exact supported_sub _ _ _ prod (supported_mono _ _ _ sub (by dsimp [size] at *; omega))

theorem reachable_support (path : List Bool) : FrameSupport (frame path) := by
  induction path using List.reverseRecOn with
  | nil => exact initial_support
  | append_singleton path t ih =>
    simpa [frame, List.foldl_append] using
      advance_support (frame path) t (reachable_arithmetic path) ih


theorem choose_lc_nat (n i : ℕ) :
    n.choose i * n.choose (i+2) ≤ n.choose (i+1)^2 := by
  have h0 := Nat.choose_succ_right_eq n i
  have h1 := Nat.choose_succ_right_eq n (i+1)
  apply (Nat.mul_le_mul_right_iff (by positivity : 0 < (i+1)*(i+2))).mp
  calc
    (n.choose i * n.choose (i+2))*((i+1)*(i+2)) =
        (n.choose i*(i+1))*(n.choose (i+2)*(i+2)) := by ring
    _ = (n.choose i*(i+1))*(n.choose (i+1)*(n-(i+1))) := by rw [h1]
    _ = (n.choose i*n.choose (i+1))*((n-(i+1))*(i+1)) := by ring
    _ ≤ (n.choose i*n.choose (i+1))*((n-i)*(i+2)) := by
      apply Nat.mul_le_mul_left
      exact Nat.mul_le_mul (by omega) (by omega)
    _ = (n.choose i*(n-i))*n.choose (i+1)*(i+2) := by ring
    _ = (n.choose (i+1)*(i+1))*n.choose (i+1)*(i+2) := by rw [← h0]
    _ = n.choose (i+1)^2*((i+1)*(i+2)) := by ring

/-- Conditional bridge to the original diagonal inequality on the top edge.
Universal reachability of Boundary is not assumed to have been proved. -/
theorem boundary_diagonal (l : Label) (h : Boundary l) (i j : ℕ)
    (htop : i+(j+2)=size l-1) :
    coeff l.p i (j+2)*coeff l.p (i+2) j ≤ coeff l.p (i+1) (j+1)^2 := by
  rw [h.2 i (j+2) htop, h.2 (i+2) j (by omega), h.2 (i+1) (j+1) (by omega)]
  exact_mod_cast choose_lc_nat (size l-1) i

#print axioms boundary_diagonal
#print axioms reachable_support
end MathGKM.Markov.V2R02Final

run_cmd do
  let env ← Lean.getEnv
  for n in [``MathGKM.Markov.V2R02Final.defect_sub,
      ``MathGKM.Markov.V2R02Final.endpoints,
      ``MathGKM.Markov.V2R02Final.compensation_witness,
      ``MathGKM.Markov.V2R02Final.reachable_support,
      ``MathGKM.Markov.V2R02Final.boundary_diagonal] do
    let some ci := env.find? n | throwError "missing declaration"
    let used := ci.getUsedConstantsAsSet.toArray.filter (fun d => d.toString.startsWith "MathGKM.Markov")
    Lean.logInfo m!"direct task dependencies {n}: {used}"

namespace MathGKM.Markov.V2R02Final
open MathGKM.Markov

def HorizontalVertical : Prop := ∀ path, let m := (frame path).mid;
  (∀ i j, InPolygon m.a m.b i j → InPolygon m.a m.b (i+1) j →
    InPolygon m.a m.b (i+2) j →
    coeff m.p i j*coeff m.p (i+2) j ≤ coeff m.p (i+1) j^2) ∧
  (∀ i j, InPolygon m.a m.b i j → InPolygon m.a m.b i (j+1) →
    InPolygon m.a m.b i (j+2) →
    coeff m.p i j*coeff m.p i (j+2) ≤ coeff m.p i (j+1)^2)

def InteriorDiagonal : Prop := ∀ path i j, let m := (frame path).mid;
  InPolygon m.a m.b i (j+2) → InPolygon m.a m.b (i+1) (j+1) →
  InPolygon m.a m.b (i+2) j → i + (j+2) < m.a + m.b - 1 →
  coeff m.p i (j+2)*coeff m.p (i+2) j ≤ coeff m.p (i+1) (j+1)^2

def AllBoundary : Prop := ∀ path i j, let m := (frame path).mid;
  i+j=size m-1 → coeff m.p i j = (Nat.choose (size m-1) i : ℤ)

theorem root_from_residuals :
    (HorizontalVertical ∧ InteriorDiagonal ∧ AllBoundary) → Conjecture63 := by
  rintro ⟨hv, hd, hb⟩
  refine ⟨endpoints.1, endpoints.2, ?_⟩
  intro path
  refine ⟨(hv path).1, (hv path).2, ?_⟩
  intro i j h0 h1 h2
  by_cases ht : i+(j+2) = size (frame path).mid-1
  · exact boundary_diagonal _ ⟨(reachable_support path).2.1, hb path⟩ i j ht
  · apply hd path i j h0 h1 h2
    have hle := h0.2
    dsimp [size] at ht
    omega

#print axioms root_from_residuals
end MathGKM.Markov.V2R02Final

run_cmd do
  let env ← Lean.getEnv
  let some ci := env.find? ``MathGKM.Markov.V2R02Final.root_from_residuals | throwError "missing reduction"
  Lean.logInfo m!"reduction direct constants: {ci.getUsedConstantsAsSet.toArray}"

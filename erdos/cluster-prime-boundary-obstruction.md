# Erdős #17: boundary-witness compression

Status: complete elementary written argument for a restricted obstruction; Lean source candidate, not yet kernel-verified. Not a resolution of the infinitude conjecture.

Sources:
- [Erdős problem 17](https://www.erdosproblems.com/17)
- [Elsholtz, On cluster primes, Acta Arithmetica 109 (2003), 281–284](https://www.math.tugraz.at/~elsholtz/WWW/papers/papers13clusteractarith.pdf), especially the boundary restriction in the proof on p. 282.
- [Lean source at immutable commit](https://github.com/Svyable/formal-conjectures/blob/f51cdd502376dba6eba147648e0f3ebcd0e5a3ac/FormalConjectures/ErdosProblems/17.lean); [verification PR](https://github.com/Svyable/formal-conjectures/pull/4).

## Exact lemma

If p is a cluster prime, 3 ≤ d ≤ p, and p−d is even, then some prime q ≤ d has p−d+q prime. Indeed, a representation p−d = q₁−q₂ with q₁ ≤ p gives q₂ ≤ d and q₁ = p−d+q₂. Its contrapositive is a finite obstruction certificate.

## Periodic exclusion

For k ≥ 0, let p=210k+97 and d=9. The difference p−9=210k+88 is even and at most p−3. The only prime candidates q₂ ≤ 9 are 2, 3, 5, 7.

| q₂ | q₁ = p−9+q₂ | Proper factor |
|---:|---|---:|
| 2 | 2(105k+45) | 2 |
| 3 | 7(30k+13) | 7 |
| 5 | 3(70k+31) | 3 |
| 7 | 5(42k+19) | 5 |

Every displayed cofactor is >1. None of the four q₁ can be prime. Thus no member of this progression is a cluster prime, whether or not p itself is prime.

This extends the familiar missing difference 88 at p=97 to a whole residue class. It does not exclude all residue classes or show that cluster primes are finite. The boundary-witness restriction is classical; the worked certificate is not claimed as new mathematics.

## Lean replay

The fork uses Lean v4.33.1. From its pinned checkout, run `lake exe cache get` and `lake build`. The three added declarations are `Erdos17.IsClusterPrime.boundary_witness`, `Erdos17.not_isClusterPrime_of_boundary`, and `Erdos17.not_isClusterPrime_210_mul_add_97`. No new sorry or axiom is introduced; existing catalog placeholders are untouched. Verify the new declarations and inspect their axiom dependencies before treating the Lean proof as checked.

# Symmetric defects and scope-safe analytic transfer

2026-12-07. Research note; elementary written proofs, no novelty or Lean certification claimed. Public mathematical observations and public bibliographic sources only.

## Move 1: positive defect rather than a balanced product

Let D be a finitely supported real random variable whose law is invariant under negation. For t != 0, M(t)=E exp(tD)=E cosh(tD). Thus
M(t)-1 >= (t^2/2) E D^2, with equality M(t)=1 iff D=0 almost surely. Also Pr(|D|>=u) <= (M(t)-1)/(cosh(tu)-1) for u>0, by monotonicity. For independent copies, M of their sum is M(t)^m. Independence is essential for this factorization. A deterministically paired D,-D has sum zero even when D != 0. If D is a displacement from a reflection axis, this is an unconditional stability bound for finite symmetric samples, not a zero-free theorem. It gives a reusable nonnegative witness when signed cancellation hides defects. A finite sample cannot certify an infinite spectrum.

## Move 2: character-filter transfer

For a finite abelian group G of order h and a subset A, use normalized Fourier coefficients c_chi = h^(-1) sum_{g in A} conjugate(chi(g)). For any nonnegative weight w on integers coprime to q with G=(Z/qZ)^*, define S_chi=sum_n w(n) chi(n). Then sum_{n mod q in A} w(n)=|A| S_1/h + sum_{chi != 1} c_chi S_chi by character orthogonality. If each nonprincipal |S_chi|<=E, the absolute error is <= E sum_{chi != 1}|c_chi| <= E sqrt((h-1) alpha(1-alpha)), alpha=|A|/h, by Parseval and Cauchy-Schwarz. A positive lower bound is an existence certificate; prime-only weights or a proved prime-power subtraction are needed to assert primality. Uniformity in the modulus and explicit constants must be supplied by the analytic input.

For a subgroup H of index d, c_chi=1/d on its annihilator, zero otherwise; the error bound improves to (d-1)E/d. For primitive roots in the cyclic group of prime modulus p, classical Möbius inversion over prime divisors of p-1 gives the indicator theta(p-1) sum_{d|p-1} mu(d)/phi(d) sum_{ord chi=d} chi, theta=phi(p-1)/(p-1). Its nonprincipal Fourier l1 mass is exactly theta(2^omega(p-1)-1). Thus a uniform prime-only estimate certifies a primitive root whenever S_1>(2^omega(p-1)-1)E. This is a standard character-sieve identity, not a new theorem about prime distribution.

## Concrete replay: Erdős 985

The literal quantification over all primes with a strictly smaller prime witness fails at p=2. For the intended odd-prime statement, McGown–Treviño–Trudgian, Resolving Grosswald's conjecture on GRH (2016), prove the least prime primitive root < sqrt(p)-2 for p>2791 under Dirichlet GRH. Source: https://campus.lakeforest.edu/trevino/GrosswaldGRH.pdf . The finite complement can be replayed without third-party dependencies:

```python
from math import isqrt
P = [n for n in range(2,2792)
     if all(n%d for d in range(2,isqrt(n)+1))]
W = []
for p in P[1:]:
    factors = [r for r in P if (p-1)%r == 0]
    q = next(q for q in P if q < p and
             all(pow(q,(p-1)//r,p) != 1 for r in factors))
    W.append((p,q))
assert len(W) == 405
assert max(q for p,q in W) == 53
assert W[-1] == (2791,53)
```

Author replay 2026-12-07 produced exactly these counts. The order criterion is exact by cyclicity of the multiplicative group of a prime field. This is reproduction, not priority: https://erdosproblems.ai/wiki/problems/integer_sequences/E0985/claims/2015_08_21_mcgown_trevino_trudgian already records the same route. The analytic proof and the upstream GRH dependency were not built here. Next useful output is a pinned formal bridge, not a new solution announcement.

## Dependency gates and next targets

Upstream https://github.com/leanprover-community/riemann-hypothesis documents riemannHypothesis, LFunction_ne_zero_of_half_lt_re and LFunction_eq_zero_re plus comparator checks. Pin an exact revision, inspect statements, compare the axiom closure against propext, Quot.sound and Classical.choice, and replay builds before labeling downstream proofs certified. Dirichlet GRH does not supply general Dedekind/Artin GRH or the nonabelian Chebotarev input in Hooley's Artin argument. Do not conflate the least prime primitive root with infinitude of primes having a fixed primitive root.

Public cross-reference https://erdosproblems.ai/wiki/library/primes/alpoge_2026_lean_proof_riemann_hypothesis_dirichlet_l_functions identifies #770(iii), #820 lower bound, #462 (one permitted), #428 and #879 as leads. These are prior claims to audit, not new discoveries. Check exact statements, current claims and hypotheses, and select an unresolved strengthened variant rather than duplicate work. For #770, audit the definition of h and the proof of subgroup amplification; do not mark other parts solved.

## Set-theory guard: Erdős 1168

No Dirichlet-GRH implication to the negative partition relation is established. A simple obstruction applies to any attempted construction using countably many countably chromatic positive-color graphs on regular kappa > 2^aleph_0. Choose a proper vertex coloring f_n: kappa -> N for each positive graph. The joint signature f: kappa -> N^N has at most continuum values. Regularity forces a fiber of size kappa, and every pair in the fiber has color zero. Thus such an encoding cannot be a negative-arrow witness in this regime. In particular, assigning positive edges using countably many bipartite cuts or countably chromatic real-distance graphs cannot solve the full problem. This is an elementary cardinal pigeonhole obstruction, not a claim of independence or novelty. If kappa <= continuum, the argument says nothing. Continue triangle-specific forcing/strong-coloring research separately.

## Evidence status

- Symmetric defect and character-filter identities: written elementary proofs, not Lean checked.
- #985 finite complement: exact local Python replay, no independent verification claim.
- GRH-dependent transfers: dependency candidates, no local kernel build.
- #1168: narrow obstruction only; no resolution.

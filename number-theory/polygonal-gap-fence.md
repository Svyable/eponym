# Polygonal gap fence

Working handle, not a priority or eponym claim. AI-assisted written reduction for [OEIS A255916](https://oeis.org/A255916), following [DeepMind issue #9678](https://github.com/google-deepmind/formal-conjectures/issues/9678). The nine surviving unlisted pairs were already reported there. This note supplies a finite bound over *all* polygonal orders, not a new universality proof.

## Exact reduction

Write P_m(t) = ((m-2)t² - (m-4)t)/2, using integer t for the first summand and nonnegative t for the other two. Fix m in {5,7} and 3 ≤ j ≤ k. Call (j,k) universal if every nonnegative integer is a sum P_m(z)+P_j(x)+P_k(y) in those domains.

If k > n, the only P_k values not exceeding n are 0 and 1: P_k(2)=k and P_k is strictly increasing on the nonnegative indices. Thus if neither n nor n−1 is in P_m(Z)+P_j(N), then k ≤ n is necessary for universality.

If j ≥ 11, then k ≥ 11 and at n=10 both nonnegative-index summands can only contribute 0 or 1. The generalized pentagonal values at most 10 are {0,1,2,5,7}; the generalized heptagonal values at most 10 are {0,1,4,7}. Neither set contains 8,9,10. Hence j ≤ 10.

For each remaining j, the following n has neither n nor n−1 in the two-summand set:

| j | m=5 | m=7 |
|---:|---:|---:|
| 3 | 65 | 51 |
| 4 | 34 | 42 |
| 5 | 33 | 11 |
| 6 | 10 | 12 |
| 7 | 11 | 10 |
| 8 | 18 | 11 |
| 9 | 18 | 12 |
| 10 | 19 | 16 |

All table entries are ≤65. For either m, |z|≥7 gives P_m(z)>65 (check z=±7 and monotonicity along each sign ray). For j≥3 and x≥11, P_j(x)≥x(x+1)/2≥66. Consequently the table is exhaustively checkable with −6≤z≤6, 0≤x≤10.

This proves the global necessary bounds 3≤j≤10 and j≤k≤the table entry. There are 164 candidate pairs for m=5 and 121 for m=7. It does not bound the represented integer n and is not sufficient for universality.

## Exact finite screening

Python 3, standard library only. The increasing rays and nonnegative summands make truncation exhaustive. A surviving pair passes this finite test only.

```python
B = {5: [65,34,33,10,11,18,18,19],
     7: [51,42,11,12,10,11,12,16]}
N = 2000
mask = (1 << (N+1)) - 1

def p(m, x):
    return ((m-2)*x*x - (m-4)*x)//2

def values(m, signed=False):
    v = {0}
    for sign in ([1,-1] if signed else [1]):
        i = 1
        while p(m,sign*i) <= N:
            v.add(p(m,sign*i))
            i += 1
    return v

for m, bounds in B.items():
    g = {p(m,z) for z in range(-6,7)}
    assert not (g & {8,9,10})
    passed, gaps = [], []
    for j, b in enumerate(bounds,3):
        pair_small = {v+p(j,x) for v in g for x in range(11)}
        assert b not in pair_small and b-1 not in pair_small
        base = sum(1 << v for v in values(j))
        pair = 0
        for v in values(m,True):
            pair |= base << v
        pair &= mask
        for k in range(j,b+1):
            bits = 0
            for v in values(k):
                bits |= pair << v
            missing = (~bits) & mask
            if missing:
                gaps.append((j,k,(missing & -missing).bit_length()-1))
            else:
                passed.append((j,k))
    print(m, len(passed)+len(gaps), len(gaps), len(passed),
          max(g[2] for g in gaps))
    print("survivors:", passed)
```

Observed counts (m, candidates, eliminated, survivors, maximum first gap among eliminated): (5,164,97,67,923) and (7,121,69,52,1722). Comparing to the source lists yields the previously reported extra pairs: (3,57) for m=5; (3,34), (3,35), (3,36), (3,37), (3,38), (3,40), (3,43), (4,38) for m=7. Every listed pair survives this screen. No claim that all survivors are universal.

## Formalization and next target

[Candidate Lean proof on the fork, immutable commit](https://github.com/Svyable/formal-conjectures/blob/93783ab7382e900dffcee6cb120b9718bba961fb/FormalConjectures/OEIS/255916.lean) — `OeisA255916.universal_index_bounds`; [PR #5](https://github.com/Svyable/formal-conjectures/pull/5). The source uses finite `decide` certificates and arithmetic bounds, with no added proof placeholders. It has not been compiled or axiom-audited in this session; do not treat it as kernel verified. Original conjectures remain open. This is public research, not a private intake payload.

Priority target: m=5, j=3, k=57. Completing the square converts its universality to the requirement that for each n≥0 some y≥0 with P_57(y)≤n admits integers u,v with u≡−1 mod 6, v odd and positive, and u²+3v²=24(n−P_57(y))+4. This identity alone does not establish existence. Finite screening is not a proof of the unbounded claim.

## Reuse and failure modes

The move works whenever the third summand has a parameter-independent initial segment followed by a parameter-dependent growing threshold. A gap in the sum of the other components plus that initial segment forces an upper bound on the parameter. It fails if a missing value is only apparent because an index ray was truncated incorrectly, if negative summands allow cancellation, or if the initial segment is not uniform. The finite certificate must include bounds on every witness, not just the desired parameter.

## Follow-up

[Inert-prime prefix obstruction](inert-prime-prefix-obstruction.md): an exact Eisenstein-norm characterization, a written CRT proof that no fixed finite third-index menu can suffice, a 100-million exhaustive scan, and a sharp witness requiring index 32. The linked Lean candidate remains unverified.

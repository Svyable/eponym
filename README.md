# Eponym: a field guide to proof moves

An index of reusable mathematical moves, organized by **where the proof is stuck**. Start with Erdős problems. Each entry records the obstacle, the hypotheses that make the move work, what it unlocks, and a failure mode. Search by those features, not just by name.

Names here are working handles, not eponyms in the historical sense. They do not claim priority. Classical inputs are credited, and written arguments, Lean checks, and open implications are kept separate.

## When two witnesses need to agree but look different

### Boundary-data shortcut
**Obstacle:** Two factorizations produce different zero-free remainders, and the downstream argument needs their center norms to agree.
**Move:** Compare the harmonic log-moduli on the boundary and take circle averages. If only nonnegativity of the center deficit is needed, use the boundary inequality directly; a second witness is unnecessary.
**Needs:** Nonvanishing and harmonic log-modulus through the closed disk, plus matching boundary moduli for the comparison.
**Breaks if:** A zero makes the log-modulus singular; boundary values alone then do not determine the same harmonic remainder.
**Example and status:** [Erdős #514 Hall assembly](https://github.com/Svyable/erdos-514/pull/42). This is a written reduction using the classical mean-value property. No independent Lean check is claimed for this particular shortcut.

## When a local counting estimate must control a large weighted band

### Prime-window transfer
**Obstacle:** A weighted sum samples primes on a broad, shifting offset band; pairwise correlation estimates are not available.
**Move:** Bracket relative windows by fixed-length windows, use a common mean-square bound for the shifted block counts, and add those errors by Minkowski. Treat thin boundary bands separately.
**Needs:** A fixed-window length small compared with the lowest retained offset, near-constant weights within each block, a common range containing every shift, and control of the clipped tails.
**Breaks if:** A pointwise-in-shift asymptotic has no common error control, or primes are no longer the only objects in the band.
**Example and status:** [Erdős #460: prime-only tail](https://github.com/Svyable/erdos-460/blob/28136f7d68c8e0624b241f1d6a0c61048649d23f/research/PrimeWindowTransfer.md). Written proof using Zaccagnini's short-window prime estimate and Li's sieve bound. The large-offset contribution is 1/2 + o(1) in dyadic mean square. The middle-scale fluctuation and pointwise conjecture remain open.

## When a conformal map might stretch the beginning of every candidate path

### Omitted-point leash
**Obstacle:** The angle chosen later must still have a short initial radial segment.
**Move:** Re-center Koebe quarter at each interior point to convert an omitted value into a differential inequality. A monotone weighted squared distance then controls speed uniformly on the first eighth of every ray.
**Needs:** Holomorphic injectivity on the disk and an omitted point at finite distance from the starting image.
**Breaks if:** Injectivity is lost or the initial-segment estimate is extrapolated to the full radius.
**Example and status:** [Erdős #514: central short-ascent bound](https://github.com/Svyable/erdos-514/blob/bff778de891986b4d1d4dd51ca15fe7722b0c38a774c70bb89b686f8b8c450bd/research/ShortAscentKoebeCentral.md). Written proof using classical Koebe quarter. The existing external Lean proof has not been replayed on the Erdős repository's pin.

## When local obstructions might not coexist globally

### Finite-prime saturation
**Obstacle:** A lower bound from an Euler product need not be sharp if its worst local residue patterns cannot occur together.
**Move:** Prescribe the small-prime patterns; at large primes forbid collisions as well as the original conflicts.
**Needs:** Local compatibility on the prescribed primes and a positive-density extension lemma at the other primes.
**Breaks if:** The extension lemma lacks global tail control, or an argument needs a uniform bound on the size of the realizing seeds.
**Example and status:** [Erdős #1103/#1109: squarefree extension pressure](erdos/squarefree-extension-pressure.md). Written proof of the exact minimum of the legal-extension density for a seed of size k, with its leading exponential rate. This does not settle the infinite growth question.

## When one pair of statistics must bound two different norms

### Hardy split-tail sandwich
**Obstacle:** A ratio of two matrix norms must stay at most 1 uniformly in dimension, but no single estimate controls numerator and denominator at the same time across the middle range of the spectrum.
**Move:** Split the spectrum into a head and a tail, and summarize the tail by the same two statistics (its mass and a moment). Bound the numerator from above and the denominator from below with those statistics. The bracket is affine in one statistic and decreasing in the other, so a finite box cover of the middle strip, checked in certified arithmetic, closes the ratio for every dimension at once.
**Needs:** A dimension-free comparison (for example a gamma-tail or Jensen bound) for each side, monotone dependence of the dimension factor so one cutoff dimension covers everything above it, and separate arguments for the low and high ends of the strip.
**Breaks if:** The two tail bounds depend on the dimension, or the strip near its lower edge contains spectra that can only occur in smaller dimensions. There the margin vanishes; for n = 33–34 the cover fails near m = 1/4 unless q ≥ 1/6 is enforced.
**Example and status:** [Kovalev's real upper Hardy inequality (6.6), all n ≥ 3](https://github.com/Svyable/unsolved-math-lab/blob/50767eb6cb6b14099d5b31e8db507b3ec918fefe/research/hardy-matrix-upper/ALL-DIMENSIONS.md), from arXiv:2607.17373 §6. The proof is computer-assisted and unrefereed. An [independent audit](https://github.com/Svyable/unsolved-math-lab/pull/20) found no gap: it replayed the 244 boxes in ball arithmetic and Lean-checked 20 supporting lemmas, including the sandwich and the box coverage. The Lean check ran locally and is not in CI. The extremal-spectrum bound, the monotonicity of F_n and the half-moment integral are checked by hand only.

## When low-genus witnesses constrain the wrong homology classes

### Character-projected adjunction

**Obstacle:** Embedded square-zero tori are available, but the target surfaces whose canonical pairings must vanish are not visibly combinations of those tori.

**Move:** Close the torus classes under a finite symmetry group and take rational character projections. In a one-dimensional character space, one nonzero projected witness spans the whole space. Determine the target surface's character from its stabilizer and normal orientation; when moving between homology and Poincaré dual cohomology, twist by the ambient orientation character. Every linear functional that vanishes on the entire torus orbit then vanishes on the target class.

**Needs:** A finite action preserving the relevant smooth representatives (or independently smoothable translated cycles); square-zero essential tori; rational character decomposition; a verified geometric-to-cellular homology bridge. For the Seiberg–Witten application require a closed oriented smooth four-manifold with b2+>1 and a basic class. The usual adjunction inequality then annihilates each torus individually, including its translates; invariance of the basic class is not required.

**Breaks if:** The projected witness is a boundary, the eigenspace has additional unspanned directions, a vertex link does not admit a smooth disk filling, or the orientation twist is omitted. Vanishing on selected branch classes does not imply all basic classes vanish or that the whole manifold is nonsymplectic.

**Example and status:** [LB-007 four-torus certificate and geometric argument](https://github.com/Svyable/unsolved-math-lab/blob/7f76dca55c13b9aa0c8f59101c70b8550939bbbe/research/4d-topology/LB007-FOUR-TORI.md). Four explicit six-edge polygons have crossing-free link diagrams and nonzero components in four one-dimensional character spaces. The finite checker was author-replayed; the geometric bridge and resulting obstruction to making twenty genus-three branch surfaces symplectic remain independently unreviewed. No Lean verification, novelty or priority claim. Classical inputs: character averaging, Poincaré duality, Seiberg–Witten adjunction (see [Ozsváth–Szabó](https://arxiv.org/abs/math/0005268)), and the [Lin–Martelli construction](https://arxiv.org/abs/2610.15698).

## When a universal difference condition reaches the edge of its witness range

### Boundary-witness compression

**Obstacle:** The assertion quantifies over all even differences below a prime, and each difference could apparently have many prime representations.
**Move:** Probe a difference at distance (d) from the upper bound (p). Any representation (p-d=q_1-q_2) with (q_1≤ p) forces (q_2≤ d). Reject a candidate (p) as soon as all prime (q_2≤ d) make (p-d+q_2) composite.
**Needs:** A fixed upper bound on the larger witness, a nonnegative admissible difference (p-d), and complete coverage of the small prime witnesses.
**Breaks if:** The larger witness may exceed the upper bound, or if a proposed factor equals the number it divides. Passing one boundary test does not imply the universal property.
**Example and status:** [Erdős #17 — boundary obstruction](erdos/cluster-prime-boundary-obstruction.md). The written argument excludes every integer of the form (210k+97) from being a cluster prime. The [Lean candidate](https://github.com/Svyable/formal-conjectures/blob/f51cdd502376dba6eba147648e0f3ebcd0e5a3ac/FormalConjectures/ErdosProblems/17.lean) is committed; [PR #4](https://github.com/Svyable/formal-conjectures/pull/4) awaits pinned-toolchain verification. The infinitude conjecture remains open. Boundary restrictions are classical; see Elsholtz (2003). No priority claim.


## When an infinite parameter search has a small missing value

### First-gap cutoff

**Obstacle:** Universality of a sum of three polygonal numbers is conjecturally classified by an infinite set of ordered parameters. A search over a large but arbitrary order bound cannot exclude all orders outside it.

**Move:** For ordinary order $k$, the values at indices zero and one are 0 and 1, and every subsequent value is at least $k$. If $n$ is missing from the sum with the third summand restricted to $\{0,1\}$, every order $k>n$ fails at that same $n$. Apply the idea first to both ordinary summands, then to the third summand row by row.

**Needs:** Nonnegative summands; the signed generalized index must still be allowed in both directions; a proved lower bound on each summand beyond its initial indices.

**Breaks if:** Negative summands permit cancellation, or the third index is generalized rather than ordinary (its value at index -1 is $k-3$). Passing a finite test does not establish universality.

**Example and status:** [Sun's OEIS A255916](https://oeis.org/A255916), following [upstream issue 9678](https://github.com/google-deepmind/formal-conjectures/issues/9678). The following written reduction and exact computation reduce the infinite ordered search to 119 surviving triples, including the nine unlisted triples already reported in that issue. No novelty, universality, or independent Lean verification is claimed. The [candidate Lean implementation](https://github.com/Svyable/formal-conjectures/commit/8af1d5e8953925a0b04a98c791160de1a68ba86a) encodes the analytical cutoffs; compilation and axiom audit are pending. AI assistance: ChatGPT GPT-6.2.

**Proof and replay.** Write $P_m(x)=((m-2)x^2-(m-4)x)/2$. For $x\ge 2$, $P_m(x)=(m-2)x(x-1)/2+x\ge m$. For $m=5,7$ and integer $z$, $P_m(z)\ge |z|$: both $z(z-1)$ and $z(z+1)$ are nonnegative, and expanding the two inequalities proves the claim. In particular, to represent $n$, signed indices satisfy $|z|\le n$ and ordinary indices satisfy $0\le x,y\le n$. If $j>10$ and $k\ge j$, both ordinary summands are restricted to 0 or 1 at $n=10$; the generalized values at most ten are $0,1,2,5,7$ for $m=5$ and $0,1,4,7$ for $m=7$. Neither list plus $\{0,1,2\}$ contains ten. Thus $3\le j\le 10$. For each row, the first gap of $G_m+P_j+\{0,1\}$ gives an upper bound for $k$.

| m | j=3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 5 | 65 | 34 | 33 | 10 | 11 | 18 | 18 | 19 |
| 7 | 51 | 42 | 11 | 12 | 10 | 11 | 12 | 16 |

The rectangle is reduced to 164 pairs for $m=5$ and 121 for $m=7$ (including row cutoffs). Exact tests through 2000 eliminate 97 and 69 pairs respectively, with largest first gaps 923 and 1722. Surviving pairs are exactly Sun's listed pairs plus $(3,57)$ for $m=5$ and $(3,34),(3,35),(3,36),(3,37),(3,38),(3,40),(3,43),(4,38)$ for $m=7$. This is a necessary condition only.

Replay using Python 3 and no third-party dependencies:

```python
from itertools import product

def p(m, x):
    return ((m - 2)*x*x - (m - 4)*x)//2

def values(m, n, signed=False):
    return {p(m, x) for x in range(-n if signed else 0, n+1)
            if 0 <= p(m, x) <= n}

def sums(a, b, n):
    return {x+y for x, y in product(a, b) if x+y <= n}

def scan(m, n=2000):
    caps = {}
    for j in range(3, 11):
        covered = sums(sums(values(m, 100, True), values(j, 100), 100),
                       {0, 1}, 100)
        caps[j] = min(set(range(101)) - covered)
    survivors, excluded = [], []
    for j, cap in caps.items():
        base = sums(values(m, n, True), values(j, n), n)
        for k in range(j, cap+1):
            missing = set(range(n+1)) - sums(base, values(k, n), n)
            if missing:
                excluded.append((j, k, min(missing)))
            else:
                survivors.append((j, k))
    return caps, survivors, excluded

for m, count, failures, last_gap in [(5, 67, 97, 923), (7, 52, 69, 1722)]:
    caps, survivors, excluded = scan(m)
    assert (len(survivors), len(excluded), max(t[2] for t in excluded)) == (
        count, failures, last_gap)
    print(m, caps, survivors)
```

The same counts and maximum gaps were reproduced with a separate bitset implementation. Remaining work: prove or refute universality for at least one unlisted surviving pair, with the ordinary-index restrictions preserved. See the [supplementary gap-fence note](number-theory/polygonal-gap-fence.md) for tighter witness bounds (13 signed indices and 11 ordinary indices), a second replay, and the quadratic-form target for (5,3,57). A congruence-class reduction to a ternary quadratic form must not silently replace nonnegative ordinary indices by arbitrary integers.

## When an existential prime claim reduces to thousands of large candidates

### Square-root and modular-certificate cover
**Obstacle:** A universal representation conjecture asks for a prime satisfying a square identity. Testing enormous candidate integers for primality is expensive and probabilistic success is not a proof.
**Move:** Split by exponent parity. For an even exponent, use injectivity of natural-number squaring to force a single candidate. For an odd exponent, bound the right side strictly between consecutive squares or otherwise certify nonsquareness. Cover every remaining index with a proper-divisor certificate or a failed Fermat congruence. Prove the certificate checker sound once, then check its finite coverage; no factoring or positive primality proof is needed for refutation.
**Needs:** An exhaustive finite index range at a specific counterexample; the correct totient (or exponent) for each index; proper divisors strictly between 1 and the candidate; candidate > 2 before using base-2 Fermat; exact modular arithmetic.
**Breaks if:** Even one index is unaccounted for, a divisor equals its candidate, or a passed Fermat test is treated as evidence of primality. A counterexample does not prove it is the least one.
**Example and status:** [Sun's OEIS A234360 conjecture 4, replay package](https://github.com/Svyable/formal-conjectures/tree/81b8021bf61b339f20e057401cb4dd2b9dd6b3f1/research/oeis-a234360). At n=3998, our separate GMP replay eliminated all 3997 indices: 3430 proper divisors, 565 failed base-2 Fermat tests, and 2 nonsquares. This reproduces the result first reported by Dev Pratap Singh on 2026-11-26; [original pinned Lean proof](https://github.com/DevSingh05/oeis-a234360/blob/2dd137006c176c1b8780f50452e9a102f695d80c/OeisA234360/Main.lean), [external kernel-check receipt and review](https://isitsolved.com/journal/2611.00360/three-of-the-four-assertions-of-suns-conjecture-3-28-oeis). Our Lean bridge is committed but not independently elaborated; the original proof has an external verification receipt. The replay package documents a guard added after the run and a separate check that it does not exclude any candidate. Neither novelty nor minimality is claimed.

## When too many independent vertices compete for a clique

### Star and double-star incidence squeeze
**Obstacle:** An induced-tree bound is local, but a Hamiltonian-path obstruction can be global: too many independent vertices share too small a neighborhood.
**Move:** Put independent vertices in rows and their clique neighborhood in columns. Lower-bound row degrees by vertex connectivity; upper-bound column degrees by the maximum induced star order. For every column pair, the symmetric difference of its neighborhoods produces an induced double-star. Count those symmetric differences again by rows. The two incidence bounds force incompatible inequalities when the independent side has at least two more vertices than the clique.
**Needs:** Independent rows, pairwise adjacent columns, positive connectivity, and induced-tree order at most connectivity plus two. All neighbors of the chosen independent vertices must be included in the columns.
**Breaks if:** Column pairs are nonadjacent (the double-star argument fails), row degrees are not bounded below, or one mistakes the resulting neighborhood inequality for a sufficient Hamiltonian-path condition.
**Example and status:** [WOWII 199 clique-neighborhood obstruction](https://github.com/Svyable/formal-conjectures/tree/7d1222049f0c7fd0df0dc20739561f29a8a1aea7/research/wowii-199). Written proof establishes |I| ≤ |N(I)|+1 whenever N(I) is a clique and the conjecture's induced-tree bound holds. A separate exact enumeration checked 39,238 incidence matrices modulo row permutations. The candidate Lean bridge formalizes the arithmetic core, not the graph double count, and has not been elaborated. The main conjecture remains open; no priority claim.

## Private discovery intake

The public field guide is distinct from the private theorem-candidate workflow. See [Private Eponym — draft intake and publication specification](PRIVATE_EPONYM.md) for the proposed Markdown spread, JSON interchange format, evidence, review and explicit release controls. Do not commit private research payloads to this public repository.

## When global estimates leave room for one bad run

### Square-root blind spot
**Obstacle:** Global Fourier and moment bounds show failures are rare, but the goal is to rule out even one long run.  
**Move:** Mask a sparse block across all large cutoffs. Removing O(√N) coefficients of size O(1/N) changes the normalized transform by O(N⁻¹ᐟ²), while the mask can create a run of length √N. Preserve monotonicity and fixed-cutoff data to see which steps survive.  
**Needs:** A global error budget that tolerates this perturbation, and local witnesses that depend on the masked block.  
**Breaks if:** The argument uses the exact local product structure. The masked predicates are not genuine rough numbers.  
**Example and status:** [Erdős #460: clustering barrier](https://github.com/Svyable/erdos-460/blob/6f4fd07ed791b82dd840684d4a44b741fbd668de/research/ClusterFourierBarrier.md). Written countermodel with exact finite replay. It refutes a proof strategy, not #460.

## When an error budget is sharp near a threshold but too expensive everywhere

### Two-cutoff margin
**Obstacle:** A monotone model margin should absorb several errors, but a global error bound loses the leading constant at the first cutoff.  
**Move:** Pay the sharp budget at the first cutoff. Put a second cutoff where the larger margin can afford the coarse budget, and use monotonicity to carry that margin through the rest of the range.  
**Needs:** A monotone margin and uniform error budgets on both pieces.  
**Breaks if:** The larger budget is already needed near the first cutoff or the margin can fall after the second one.  
**Example and status:** [Erdős #855: two-cutoff assembly](https://github.com/Svyable/formal-conjectures/blob/6fd79aa45e11484e206efc2cb66820aa6298fc9f/research/erdos-855/Reduction.lean). The abstract transfer is Lean-checked with standard axioms. The application to the published RH variants of Chahal–Elma–Fellini–Vatwani–Vo is not yet fully Lean-checked.

## When nearby periods drift too slowly to open a gap

### Three-modulus beat gap
**Obstacle:** A large density of allowable local residues says little about the next allowable integer at a prescribed endpoint.  
**Move:** Give three nearby square moduli different marked phases. Two force any survivor into a narrow middle strip; the third excludes it. In coordinates `j = mq + d`, the competing residues move by only `mΔ`, so the exclusion persists for order `q²/Δ` offsets.  
**Needs:** Saturated local half-intervals, nearby moduli, and a realization argument putting the marked phases at the actual maximum of a genuine seed.  
**Breaks if:** The moduli drift apart too quickly, or the desired comparison requires finer control of the endpoint than the realization supplies.  
**Example and status:** [Erdős #1103: three-modulus construction](https://github.com/Svyable/formal-conjectures/blob/61068a56cd96bca1b13038cc1edca9756f02bccb/research/erdos-1103/THREE-MODULUS-BEAT-GAP.md). Written proof of an order k³ᐟ²/log k lower gap for some size-(k) seeds, with 819,815 exact modular checks. This is not a lower bound for the greedy sequence.

## Entry template

- Working name and the obstacle in plain language
- Exact inputs and conclusion
- What fails when an input is removed
- Example with a permanent source link
- Prior art and verification status

## When one comparison must work for every function, but comparisons depend on the function

### Dominating-family step menu
**Obstacle:** A universal comparison menu must handle every algebraically transcendental entire $f$, but the comparison that works for a given $f$ is built from that $f$'s own path to infinity. No single comparison can serve all $f$.
**Move:** Build one adaptive comparison $D$ per $f$ from its path, extract the integer thresholds $a(n)$ where $D$ first exceeds $n$, and dominate the threshold sequence with a member $h$ of a dominating family. Convert each dominating sequence into a nondecreasing step function $P_h$ that jumps at $\max(n, h(n))$. The family $\{P_h\}$ is then a universal menu whose size is the dominating number.
**Needs:** A path to infinity per $f$ on which $|f| \to \infty$ (part (i) of Erdős 514); a dominating family in $\mathbb{N}^\mathbb{N}$; the dictionary between integer threshold sequences and step comparisons.
**Breaks if:** No dominating family of the claimed size exists, or the thresholds of some $f$ escape every member of the family.
**Example and status:** [Erdős #514: exact size of a universal comparison menu is the dominating number](https://github.com/Svyable/erdos-514/blob/main/paper/dominating-number-menu.tex). The classification is Lean-proved (`exact_threshold_unconditional`, axiom-clean) and the note is the upper-bound half. The dominating number is uncountable, so no countable menu is universal.

## When one function must defeat every member of a candidate menu at once

### Radial envelope
**Obstacle:** To show no smaller menu is universal, a single function must defeat every comparison in the candidate family simultaneously, growing fast in the radial maximum while staying slow along every escaping path.
**Move:** Given any growth target $g$, build a transcendental entire $f$ with $M_f(n) \ge g(n) + e^n$ at integers, but with $|f(\gamma(t))| \le \exp(|\gamma(t)|^C)$ along every escaping path on which $|f| \to \infty$. The radial maxima defeat the menu's thresholds; the pathwise envelope keeps $f$ below every comparison the menu could offer.
**Needs:** The radial form of Hayman's theorem (a fast-growing entire function can be slow on every path); Laplace-integral spikes in disjoint sectors.
**Breaks if:** The envelope cannot be kept sub-exponential on some escaping path, or the radial maxima do not clear the menu's thresholds.
**Example and status:** [Erdős #514: radial envelope lemma](https://github.com/Svyable/erdos-514/blob/main/paper/dominating-number-menu.tex). Lemma `envelope` in the same note; the lower-bound half of the 𝔡 classification. Written proof with a compressed sketch; the full version is in the repo's `paper/erdos514.tex`.

## When a finite menu of additive shifts appears to cover everything

### Inert-prime shift fence

**Obstacle:** Exact scans suggest that a small fixed set of third indices may suffice in a universal ternary polygonal sum. A finite prefix cannot establish this.

**Move:** Complete the square in the first two summands. Assign a distinct inert prime to each shift in the proposed finite menu. Use CRT modulo the squares of those primes to force the corresponding binary norms to have valuation one. An inert prime dividing a binary norm divides both coordinates, so valuation one is impossible.

**Needs:** An exact binary-norm identity, infinitely many suitable inert primes not dividing the affine scaling coefficient, and a finite menu. For exact membership in the A255916 bases, the parity and congruence conditions must also recover the original signed and ordinary index domains.

**Breaks if:** A prime splits or ramifies, a scaling coefficient is noninvertible, or the argument is used to exclude an unbounded menu. Excluding all indices up to B does not imply that the full ternary sum fails.

**Example and status:** [A255916 binary norm reduction and CRT obstruction](https://github.com/Svyable/formal-conjectures/blob/f27837c89e1cf060f65f715b9b2ff6d242acc6a5/research/oeis-a255916/BINARY-NORM.md). Written proof: for each of the nine unlisted triples and every B, infinitely many n admit no representation with third index at most B. Exact C++ replay found no unrestricted gap through 100,000,000 for any triple; independent binary membership checks agreed through 100,000. CRT certificates exclude indices 0–33 at explicit large integers. The [Lean algebraic core](https://github.com/Svyable/formal-conjectures/blob/f27837c89e1cf060f65f715b9b2ff6d242acc6a5/research/oeis-a255916/NormObstruction.lean) is a candidate, not kernel-replayed. The original conjectures remain open. Classical inputs: quadratic norm anisotropy, binary form classification, Dirichlet's theorem, CRT. No novelty or priority claim. AI assistance: ChatGPT GPT-6.2.

# Squarefree extension pressure (Erdős #1103/#1109)

**Written proof of a separate subproblem.** Given a finite nonempty set A of positive integers whose pair sums (including diagonal sums) are squarefree, how sparse can the set of legal one-point extensions be? There is an exact answer for the **minimum over seeds of a given cardinality**, even though Erdős #1103's infinite growth question is open.

For k≥1 let δ(A) be the natural density of integers x>max A such that A∪{x} again has squarefree sums. Put r_p(A)=|A mod p²|. Then

    δ(A) = (1/4) ∏_(p odd prime) [1−(1+r_p(A))/p²],

and the minimum over all admissible seeds A of size k is

    δ_k = (1/4) ∏_(p odd prime) [1−(1+min(k,(p²−1)/2))/p²].

In fact, −log δ_k ∼ 4 log(1+√2) √k/log k as k→∞. One infinite sequence attains the minimum at **every** prefix size k. This does not give a uniform threshold for counting extensions or resolve #1103.

## Local counts and passage to actual integers

Because 2a is squarefree, every a is odd and squarefree. Since a+a′ must avoid 0 modulo 4, all elements of a nonempty A have the same residue 1 or 3 modulo 4, and x must match it. For each odd prime p, the residues occupied by A modulo p² avoid 0 and contain at most one from each pair {r,−r}. The forbidden residues for x are 0 (from 2x) and −a for each a in A (from x+a); there are exactly 1+r_p(A). Thus r_p(A)≤min(k,(p²−1)/2), proving the indicated product lower bound once the density formula is established.

For primes up to Y, the Chinese remainder theorem gives exactly the finite product as a periodic density. For larger odd primes, each equation x+a≡0 mod p², with a∈A∪{0}, has at most X/p²+1 solutions up to X. Only p≤√(X+max A) can matter. The discrepancy divided by X is therefore at most (k+1)Σ_(p>Y)p⁻²+o(1) at fixed A and Y. Take X→∞ then Y→∞. This also proves the conditional formula when x is prescribed modulo a fixed product of prime squares, provided the prescribed classes do not violate the corresponding local tests: impose those classes exactly in the finite CRT calculation; the same absolute tail estimate applies.

## Why the product is a minimum

In fact every minimizing seed extends to another one, and therefore minimizers can be nested. Start with A={1}, which minimizes every odd-prime factor for k=1. Suppose a minimizing seed A has size k. It must attain every local maximum for r_p(A): a strict loss at even one prime raises that factor strictly while no other factor can fall below its positive target.

For odd primes with p²≤2k+1, the projection is already saturated. Prescribe x to be in any one occupied class there; this is legal and retains the local maximum for k+1. Prescribe the seed's class modulo 4 as well. For every other odd prime forbid 0 and both ±a modulo p² for each a∈A. Excluding −a preserves squarefree sums; excluding +a ensures x is a new residue. There are at most 2k+1 excluded classes and p²>2k+1, so no prime is obstructed. The conditional CRT-and-tail proof applies to the positive integer translates x, x+a and x−a for x>max A. Beyond a truncation Z, their total discarded density is O(k∑_(p>Z)p⁻²)+o(1), and the conditional Euler product is positive. Hence infinitely many integers make legal extensions satisfying these additional conditions. At each unsaturated prime the new projection size is k+1, exactly its new maximum. All local factors are therefore minimized again, so induction yields an infinite sequence with every prefix minimizing.

For a small exact witness, k=4 is attained by A={1,29,57,85}: all entries are 1 modulo 4, fill classes 1,2,3,4 modulo 9, and have differences 28,56,84, none divisible by an odd prime square. The distinct pair sums including diagonals are 2,30,58,86,114,142,170, all squarefree.

The two-sided logarithmic order follows by splitting at √(2k+2). Up to that cutoff every factor is (p²−1)/(2p²), so the contribution has order π(√(2k+2)). Above the cutoff the sum of negative logs is O(k Σ_(p>√(2k+2))p⁻²)=O(√k/log(k+2)) by partial summation and the prime-counting upper bound.

## Leading constant

Let x=√(2k). The primes p≤x contribute π(x) log 2+O(1), since the extra logarithms of 1−p⁻² are summable. Moving the threshold from √(2k+2) to x costs O(1). Above x, replacing k+1 by k changes the sum by O(1): the logarithm has bounded derivative on the corresponding interval and Σ_p p⁻² converges. Thus the prime number theorem gives, after division by x/log x, the limiting coefficient

    log 2 + ∫_1^∞ −log(1−1/(2t²)) dt.

Indeed on each fixed [1,T], the counting measures of p/x divided by x/log x converge on intervals to Lebesgue measure by the prime number theorem; finite step approximations suffice. The tail t>T is O(1/T) uniformly for large x, by −log(1−1/(2t²))≪t⁻² and the prime-counting upper bound. If b=1/√2, integration by parts evaluates the displayed coefficient as b log((1+b)/(1−b))=√2 log(1+√2). Finally x/log x∼2√(2k)/log k.

## The square-root crossover and the coefficient 8√2

**Written derivation; proof-method coefficient, not an intrinsic growth constant.** The same local cap that determines the minimum density also produces a useful balance of first moments. Write K=k+1, z=√(2K), and let g_p^*=(1+min(k,(p²−1)/2))/p² be the largest possible forbidden fraction at an odd prime.

Below z, opposite-pair symmetry limits the forbidden fraction to approximately 1/2. Above z, the cardinality of the seed limits it to K/p². The transition is where these restrictions meet: p²/2=K. The bounded sum of the corrections 1/(2p²), and the possible change at the single threshold p²=2k+2, do not affect the leading order.

By the prime number theorem and partial summation, Σ_(p>z) p⁻² ∼ 1/(z log z). Hence the two contributions balance:

    Σ_(odd p≤z) g_p^* ∼ (1/2)π(z) ∼ √2 √k/log k,
    Σ_(p>z) g_p^*   ∼ K/(z log z) ∼ √2 √k/log k.

In particular the extremal first moment satisfies

    λ_k^* = Σ_(p odd) g_p^* ∼ 2√2 √k/log k.

Both leading contributions are attained by the minimizing seeds constructed above. For an arbitrary seed, the corresponding first moment is at most λ_k^*. Equality of the two contributions is a property of this extremal envelope, not a claim about every individual seed.

### A reusable proof move: balance the cap against the tail

When a prime-indexed constraint is bounded by both a fixed fraction and an inverse-square cardinality bound, split at their intersection rather than selecting a cutoff arbitrarily. Evaluate the head by prime counting and the tail by partial summation. This identifies the natural first-moment scale and separates structural constants from losses introduced by a counting argument.

Here is why the number 8√2 appears in one Bonferroni design. For a finite block of odd primes let λ=Σ g_p and Π=∏(1−g_p), where g_p is the actual forbidden fraction. Because g_p≤5/9, one has −log(1−g_p)≤(3/2)g_p and Π≥exp(−3λ/2). For j≥4λ+20 the elementary symmetric sum obeys

    e_j(g) ≤ (eλ/j)^j
           ≤ exp(−(log 4−1)(4λ+20))
           ≤ Π/100.

Thus an odd truncation degree m chosen as the least odd integer at least 4λ+20 suffices for a small relative main-term error. Its worst-case degree over finite prime blocks is at most

    (8√2+o(1)) √k/log k.

For blocks containing the crossover and extending to y=√k log²(k+2), the extremal first moment has the same leading asymptotic as λ_k^*. The absolute residue-tuple rounding budget can then be bounded using Σ_(p≤y) f_p≤K y and Σ_(j≤m+1)(K y)^j/j!. Taking logarithms, with the uniform degree cap above and Stirling's bound, gives at most (8√2+o(1))√k. The primes beyond y need their own estimate; this calculation alone is not a next-term theorem.

The two factors have different meanings:

- **2√2:** the extremal forbidden-event first-moment coefficient, coming from the equal contributions on either side of the square-root crossover.
- **4:** a sufficient Bonferroni depth multiplier, chosen to make a relative error small. It is not known or asserted to be optimal.

Their product is 8√2. It should not be confused with the exact density exponent 4 log(1+√2) derived in the preceding section. Nor does it establish that the first legal extension has a gap at either exponential scale. A short-interval proof must control rounding and conditioning on additional prime-square classes, not just the Euler product or its first moment.

The notation also has a personal resonance for the author: 82, a favorite number associated with infinity and infinite love. That association is a mnemonic, not mathematical evidence or a claim of significance beyond the derivation.

## Reusable move and scope

Working name: **finite-prime saturation**. Start with an Euler product of local constraints. Realize the finitely many small-prime extremizers by prescribing residues. Enforce every large-prime extremizer by forbidding collisions as well as the original conflicts, whenever the enlarged excluded set is still smaller than the modulus. Here the conditional positive-density lemma turns this simultaneous prescription into a genuine minimizing seed. This does not give a uniform bound on the size of those seeds or on the first legal extension; that is why it does not give a growth resolution.

Known background: [van Doorn and Tao, §1.3](https://arxiv.org/html/2512.01087v2#S1.SS3) uses opposite-residue exclusion and studies growth; [the first version](https://arxiv.org/html/2512.01087v1#S1.SS3) includes the subexponential construction. [Formal Conjectures PR #8421](https://github.com/google-deepmind/formal-conjectures/pull/8421) already covers the main #1103 statements, so this supplement is distinct. No novelty or Lean verification claim is made. A narrow Lean target is the finite opposite-pair count; the density and sharpness are separate.

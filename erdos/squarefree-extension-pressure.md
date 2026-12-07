# Squarefree extension pressure (Erdős #1103/#1109)

**Written proof of a separate subproblem.** Given a finite nonempty set A of positive integers whose pair sums (including diagonal sums) are squarefree, how sparse can the set of legal one-point extensions be? There is an exact answer for the **infimum over seeds of a given cardinality**, even though Erdős #1103's infinite growth question is open.

For k≥1 let δ(A) be the natural density of integers x>max A such that A∪{x} again has squarefree sums. Put r_p(A)=|A mod p²|. Then

    δ(A) = (1/4) ∏_(p odd prime) [1−(1+r_p(A))/p²],

and the infimum over all admissible seeds A of size k is

    δ_k = (1/4) ∏_(p odd prime) [1−(1+min(k,(p²−1)/2))/p²].

In fact, −log δ_k ∼ 4 log(1+√2) √k/log k as k→∞. This is an infimum, not a claim of an attaining seed, a finite uniform threshold for counting extensions, or a resolution of #1103.

## Local counts and passage to actual integers

Because 2a is squarefree, every a is odd and squarefree. Since a+a′ must avoid 0 modulo 4, all elements of a nonempty A have the same residue 1 or 3 modulo 4, and x must match it. For each odd prime p, the residues occupied by A modulo p² avoid 0 and contain at most one from each pair {r,−r}. The forbidden residues for x are 0 (from 2x) and −a for each a in A (from x+a); there are exactly 1+r_p(A). Thus r_p(A)≤min(k,(p²−1)/2), proving the indicated product lower bound once the density formula is established.

For primes up to Y, the Chinese remainder theorem gives exactly the finite product as a periodic density. For larger odd primes, each equation x+a≡0 mod p², with a∈A∪{0}, has at most X/p²+1 solutions up to X. Only p≤√(X+max A) can matter. The discrepancy divided by X is therefore at most (k+1)Σ_(p>Y)p⁻²+o(1) at fixed A and Y. Take X→∞ then Y→∞. This also proves the conditional formula when x is prescribed modulo a fixed product of prime squares, provided the prescribed classes do not violate the corresponding local tests: impose those classes exactly in the finite CRT calculation; the same absolute tail estimate applies.

## Why the product is the exact infimum

Fix any finite prime cutoff Y. At each odd p≤Y, select min(k,(p²−1)/2) nonzero representatives of distinct opposite pairs. Assign these residues surjectively to k labeled slots, independently at each prime; put every slot in class 1 modulo 4. Fill the slots in order with increasing positive integers. For the next slot, its prescribed classes are already compatible with the diagonal and all preceding slots at every prescribed prime. At the other primes the preceding valid seed again forbids at most (p²+1)/2 residues. The conditional density argument above supplies infinitely many choices because its Euler product is positive: finitely many factors are positive, and the remaining deficits have a convergent sum. This also works for the empty seed with the prescribed class 1 modulo 4. Hence every finite list of saturated local projections can be realized by one genuinely squarefree-summing seed, not only by an abstract CRT residue vector.

For that seed, δ(A) is at most (1/4) times the product of the target factors through Y, since the remaining factors are ≤1. Taking Y→∞ proves equality for the infimum. The two-sided logarithmic order follows by splitting at √(2k+2). Up to that cutoff every factor is (p²−1)/(2p²), so the contribution has order π(√(2k+2)). Above the cutoff the sum of negative logs is O(k Σ_(p>√(2k+2))p⁻²)=O(√k/log(k+2)) by partial summation and the prime-counting upper bound.

## Leading constant

Let x=√(2k). The primes p≤x contribute π(x) log 2+O(1), since the extra logarithms of 1−p⁻² are summable. Moving the threshold from √(2k+2) to x costs O(1). Above x, replacing k+1 by k changes the sum by O(1): the logarithm has bounded derivative on the corresponding interval and Σ_p p⁻² converges. Thus the prime number theorem gives, after division by x/log x, the limiting coefficient

    log 2 + ∫_1^∞ −log(1−1/(2t²)) dt.

Indeed on each fixed [1,T], the counting measures of p/x divided by x/log x converge on intervals to Lebesgue measure by the prime number theorem; finite step approximations suffice. The tail t>T is O(1/T) uniformly for large x, by −log(1−1/(2t²))≪t⁻² and the prime-counting upper bound. If b=1/√2, integration by parts evaluates the displayed coefficient as b log((1+b)/(1−b))=√2 log(1+√2). Finally x/log x∼2√(2k)/log k.

## Reusable move and scope

Working name: **finite-prime saturation**. Start with an Euler product of local constraints; to prove its extremal value is sharp, realize all the worst local projections on each finite list of primes, then let the list grow. Here the conditional positive-density lemma is what turns local data into globally valid finite seeds. This does not give a uniform bound on the size of those seeds or on the first legal extension; that is why it does not give a growth resolution.

Known background: [van Doorn and Tao, §1.3](https://arxiv.org/html/2512.01087v2#S1.SS3) uses opposite-residue exclusion and studies growth; [the first version](https://arxiv.org/html/2512.01087v1#S1.SS3) includes the subexponential construction. [Formal Conjectures PR #8421](https://github.com/google-deepmind/formal-conjectures/pull/8421) already covers the main #1103 statements, so this supplement is distinct. No novelty or Lean verification claim is made. A narrow Lean target is the finite opposite-pair count; the density and sharpness are separate.

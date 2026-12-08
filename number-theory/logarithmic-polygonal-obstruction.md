# Logarithmic obstructions to bounded-index polygonal representations

**Attribution:** Svyable research project (Sven Hardy Benson). Proof developed by ChatGPT GPT-6.2 in an AI-assisted research session, 8 December 2026. This is a timestamped research contribution, not a claim of human-only authorship, established novelty, or independent acceptance. Version 1.

## Abstract

Let P_m(t)=((m−2)t²−(m−4)t)/2. For each fixed integer k≥3 there is C_k>0 such that, for every sufficiently large integer Y, some n with Y²≤n≤exp(C_k Y) admits no representation n=P_5(z)+P_3(x)+P_k(y) with z∈Z, x∈N and 0≤y≤Y. In particular, no o(log n) bound on the third index can hold for every sufficiently large n, even if the underlying ternary sum is universal. The proof exploits the half-size residue image of a quadratic polynomial at inert Eisenstein primes, followed by a CRT cleanup. It strengthens the earlier finite-prefix argument, which assigned a separate prime to each index and by the prime number theorem in arithmetic progressions gave only an exp(O(Y log Y)) height bound.

## Theorem

For every fixed integer k≥3, there exist constants C_k>0 and Y_k≥2 such that for every integer Y≥Y_k there is an integer n satisfying

    P_k(Y)+Y² ≤ n ≤ exp(C_k Y)

and for all integers z and nonnegative integers x,y with y≤Y,

    n ≠ P_5(z)+P_3(x)+P_k(y).

Equivalently, along an unbounded sequence of targets n, either n has no representation at all, or every representation has y>c_k log n for some c_k>0. This statement does not assert that any particular triple is universal.

## Proof

**1. Norm obstruction.** If r=P_5(z)+P_3(x), put a=3z−x−1 and b=2x+1. Direct expansion gives 6r+1=a²+ab+b². For a prime p≡2 mod 3, if p divides this norm, then p divides both a and b. Indeed, if b is nonzero mod p, t=a/b satisfies t²+t+1=0, hence t³=1 and t≠1 (since p≠3), contradicting 3∤p−1. Otherwise a²=0 mod p. Thus p² divides the norm. In particular, a residual integer r with p dividing 6r+1 exactly once is not a binary sum.

**2. A covering lemma for one prime.** Fix an odd prime p≡2 mod 3 not dividing k−2, with p≥5. For any finite set S of third indices, there is a residue b mod p² such that at least

    δ_p |S|,  where δ_p=2(p−1)/(p(p+1)),

of its members y satisfy 6(b−P_k(y))+1≡0 mod p but not mod p².

To prove it, let A be the image of y ↦ P_k(y)−6⁻¹ mod p over F_p. Completing the square shows |A|=(p+1)/2 since the leading coefficient (k−2)/2 is nonzero. Choose b uniformly among residues mod p² whose reduction lies in A. For each fixed y, exactly p−1 of the p lifts of its required residue mod p make the expression divisible by p but not by p², since 6 is invertible mod p². The probability of covering this y is (p−1)/(p|A|)=δ_p, independently of y. Linearity of expectation proves the lemma. This also proves a deterministic greedy choice exists; independence between y is not required.

**3. Sieve the prefix.** Set Z=floor(sqrt(Y)), initially S={0,…,Y}. For each prime p≤Z satisfying the conditions in step 2, select the lemma's residue b_p and remove its covered indices. The remaining number R satisfies

    R ≤ (Y+1) ∏(1−δ_p) = O_k(Y/log Y).

Indeed δ_p=2/p+O(1/p²), and log(1−δ_p)=−2/p+O(1/p²). Mertens' theorem for the progression 2 mod 3 gives Σ_{p≤Z,p≡2 mod 3} 1/p=(1/2)log log Z+O(1), so the product is O_k(1/log Z). Excluding finitely many primes changes only the constant.

**4. CRT cleanup.** For each remaining y choose a distinct prime q_y in (Y²,2Y²] congruent to 2 mod 3, excluding primes dividing 6(k−2). There are more than R such primes for large Y by the prime number theorem in arithmetic progressions. Require

    6(n−P_k(y))+1 ≡ q_y (mod q_y²).

The condition fixes one residue modulo q_y² because 6 is invertible. Combine these residues and the selected b_p modulo p² via the Chinese remainder theorem. The modulus M is a product of pairwise coprime prime squares and satisfies

    log M ≤ 2 Σ_{p≤Z} log p + 2 R log(2Y²) = O_k(Y).

The first term is at most 2Z log Z=o(Y), even without a prime estimate; the second is O_k(Y) by step 3. Pick the least nonnegative representative of the CRT class at or above P_k(Y)+Y². It is less than P_k(Y)+Y²+M, which is at most exp(C_k Y) after adjusting C_k.

**5. Finish.** Each index 0≤y≤Y was either removed by a small prime or assigned a cleanup prime. Its residual satisfies the exact-once divisibility obstruction of step 1. Thus no permitted representation exists. As Y grows, n≥Y² tends to infinity and log n≤C_kY, so every possible representation has y>Y≥(log n)/C_k. ∎

## Significance and limitations

The proof applies to every ordinary polygonal order k≥3, including the outstanding (5,3,57) candidate from [DeepMind issue #9678](https://github.com/google-deepmind/formal-conjectures/issues/9678). It is independent of an affirmative universality result. The improvement comes from choosing the shift residue from the polynomial's image, doubling the local covering probability relative to a uniform residue, and then using inexpensive CRT cleanup. The theorem does not give an upper bound for the least index, determine a sharp asymptotic, or settle Sun's classifications. No explicit value of C_k is claimed.

## Classical inputs and prior-art boundary

- K. S. Williams, [Mertens' theorem for arithmetic progressions](https://people.math.carleton.ca/~williams/papers/pdf/057.pdf), J. Number Theory 6 (1974), 353–359.
- PNT in arithmetic progressions, e.g. [MIT 18.785 lecture notes on primes in arithmetic progressions](https://math.mit.edu/classes/18.785/2018fa/LectureNotes18.pdf).
- Related gap constructions: R. Dietmann, C. Elsholtz, A. Kalmynin, S. Konyagin, J. Maynard, [Longer gaps between values of binary quadratic forms](https://doi.org/10.1093/imrn/rnac130), IMRN 2023. This is important prior art for CRT obstructions involving binary quadratic forms.
- K. Ford, S. Konyagin, J. Maynard, C. Pomerance, T. Tao, [Long gaps in sieved sets](https://math.dartmouth.edu/~carlp/longgaps.pdf). Related general sieve-covering techniques.
- Predecessor within this project: [Inert-prime prefix obstruction](inert-prime-prefix-obstruction.md), the fixed finite-prefix result and norm bridge.

The specific quadratic-image covering argument and logarithmic index bound are the contribution presented here. A targeted literature search did not establish a prior statement identical to this theorem; that is not an exhaustive novelty review. No priority or eponym claim is asserted pending independent review.

## Evidence and review status

The accompanying [Python certificate construction](verify-logarithmic-obstruction.py) constructs and exhaustively checks finite prefixes at k=57, using greedy residue selection and CRT. It was executed for Y=32,100,256,512,1024. It verifies actual exact-once divisibilities, not asymptotic constants. These checks support the construction; the general theorem is a written proof using the cited classical estimates. The theorem is not yet independently reviewed or Lean-formalized; the existing norm-obstruction Lean candidate is [fork PR #11](https://github.com/Svyable/formal-conjectures/pull/11). No kernel-verification claim is made for this theorem.

Requested independent review: assess the quadratic-image covering lemma, asymptotic height bound and related prior art, then determine whether this is an original mathematical contribution appropriate for a citable registry or publication.

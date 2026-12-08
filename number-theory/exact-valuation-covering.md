# Sharp local covering and an improved logarithmic polygonal obstruction

**Attribution:** Svyable research project (Sven Hardy Benson); mathematical derivation and code developed by ChatGPT GPT-6.2, 8 December 2026. Version 3 supplement to the [attributed version 2 manuscript](https://github.com/Svyable/eponym/blob/e8630b6a159f0a47582e5843deb3082017f9aa16/number-theory/logarithmic-polygonal-obstruction.md). Written proof, author-side exact replay. Originality and external acceptance remain unconfirmed.

## 1. Exact local covering theorem

Fix an integer k≥3 and a prime p≥5, p≡2 mod 3. Put f(y)=P_k(y), interpreted modulo p² using the inverse of 2. For an arbitrary nonempty finite S⊂N, a residue b modulo p² covers y∈S when f(y)≡b mod p but f(y)≠b mod p². In the original representation problem take n≡b−6⁻¹ mod p²; this forces valuation exactly one in 6(n−P_k(y))+1.

Define the guaranteed covering fraction as the infimum over S of the maximum, over b, of the fraction covered. Then the exact value is

    d_p(k) = 2/(p+2)           if p∤k−2,
             (p−1)/p²         if p|k−2.

The infimum is attained by finite sets of distinct nonnegative indices.

**Quadratic case.** Complete the square over Z/p²Z. Modulo p the image has one critical value and (p−1)/2 noncritical values, each of the latter having two distinct roots. For any lift of a noncritical value modulo p², each root lifts uniquely: expand f(u+pt)≡f(u)+pt f'(u) mod p², and solve for t mod p since f'(u) is nonzero mod p. Thus each noncritical image class contains all p possible lifts, each with two preimages. For the critical root the derivative vanishes, so its p lifts all map to the same unique critical lift.

Let C be the maximum covered weight, allowing arbitrary nonnegative weights on indices. The critical class has total weight at most C, since a choice of b at that class other than its unique lift covers all its weight. For any noncritical class let W be its total weight and w_j the weight at lift j, j=0,…,p−1. All p inequalities W−w_j≤C hold. Adding gives (p−1)W≤pC. Adding over (p−1)/2 classes and including the critical class gives

    total weight ≤ (1+p/2) C.

Hence the claimed fraction 2/(p+2). Sharpness: assign weight one to each of the p lifts of every noncritical class, and weight p−1 to the unique critical lift. Every choice covers weight at most p−1, while total weight is (p−1)(p+2)/2. This integer weight distribution is realized by a finite set of distinct indices: for each output lift choose an input representative and add different multiples of p² until its prescribed weight is realized.

**Linear case.** If p|k−2, the coefficient of y is 1 modulo p, so f is linear and bijective modulo p, with derivative 1 modulo p. The lifting calculation gives bijectivity modulo p². Each y is covered by exactly p−1 of the p² possible b; averaging gives (p−1)/p², attained by S={0,…,p²−1}. ∎

**Product extension.** For any finite collection of distinct allowed primes, the optimal worst-case fraction covered by the union of their chosen residues is exactly 1−∏_p(1−d_p(k)). The lower bound follows by applying the preceding lemma greedily to surviving indices. For sharpness use the product of the integer weight distributions above; CRT realizes every tuple of input representatives in one residue class modulo the product of prime squares. Realize integer multiplicities with distinct nonnegative indices in each such class. Under the normalized product distribution the local covering events are independent, so the fraction left uncovered by any simultaneous residue choices is at least ∏(1−d_p(k)). Choices attaining the local maxima attain equality. This is a worst-case finite-set result, not a claim of independence for arbitrary initial intervals.

## 2. Exact periodic density

For uniform input residues modulo p², the maximal fraction covered is

    a_p(k) = 2(p−1)/p²       if p∤k−2,
             (p−1)/p²        if p|k−2.

Indeed, the noncritical class has 2p inputs in total and exactly two at each lift, so it covers 2(p−1). The critical class has p inputs and covers at most p, which is smaller than 2(p−1). In the linear case bijectivity gives p−1 inputs. The uniform input distribution is not in general the worst-case distribution of section 1.

## 3. Stronger asymptotic theorem

Define the normalized prime product

    L*_k = lim_{Z→∞} (log Z) ∏_{5≤p≤Z, p≡2 (mod 3)} (1−a_p(k)).

The limit exists and is positive by Mertens' theorem in arithmetic progressions, since the finitely many exceptional primes only modify a positive constant and 1−a_p(k)=(1−1/p)²+O(p⁻²) elsewhere.

For every ε>0 and all sufficiently large Y there is an integer n with

    P_k(Y)+Y² ≤ n ≤ exp((2 L*_k+ε)Y)

which has no representation n=P_5(z)+P_3(x)+P_k(y) with z∈Z, x,y∈N and y≤Y. Consequently limsup H_k(n)/log n ≥ 1/(2 L*_k), where H_k is the least permitted index or +∞.

**Proof.** Fix B≥5 independently of Y. For all inert primes from 5 to B choose residues attaining a_p(k) in the uniform distribution. CRT in the input variable y shows that the surviving fraction on each complete period of length Q=∏_{p≤B}p² (inert primes ≥5 only) is exactly ∏_{p≤B}(1−a_p(k)). On {0,…,Y}, the remaining count is at most (Y+1) times this fraction plus Q. As B is fixed, the additive error is O_B(1).

For each inert prime B<p≤Z=floor(Y/(log Y)²), use the sharp greedy bound d_p(k). The remaining count is bounded by

    [(Y+1)∏_{p≤B}(1−a_p(k))+Q] ∏_{B<p≤Z}(1−d_p(k)).

All products here and below use only inert primes ≥5. For p∤k−2, a_p(k)−d_p(k)=O(p⁻²), and for p|k−2 the two are equal. Hence the tail ratio ∏_{p>B}(1−d_p)/(1−a_p) converges to 1 as B→∞. For fixed B and Y→∞, the preceding count divided by Y/log Y has limsup at most L*_k times that tail ratio. Choose B sufficiently large, depending on ε but not on Y, so this is at most L*_k+ε/8. Then for all sufficiently large Y the actual count R is ≤(L*_k+ε/4)Y/log Y.

As in version 2, choose distinct cleanup inert primes in (Y,AY] with A>1+2(L*_k+ε/4), available by the prime number theorem in arithmetic progressions. Impose exact-once divisibility for each remaining index and combine all conditions in n using CRT. The log modulus is at most 2Z log Z+2R log(AY)≤(2L*_k+ε/2+o(1))Y. Select a representative at least P_k(Y)+Y², incurring only an additive polynomial cost in n. For sufficiently large Y this gives the desired upper bound. The Eisenstein norm obstruction in the earlier manuscript excludes every covered index, completing the proof. ∎

## 4. Explicit rapidly converging constant

Let χ be the nontrivial character modulo 3, so L(1,χ)=π/(3√3). If A(Z) and B(Z) are the products of (1−1/p) over split and inert primes respectively (including 2 in B), then ordinary Mertens gives (2/3)A(Z)B(Z)~e^(−γ)/log Z; the Euler product at 1 gives B(Z)/A(Z)→L(1,χ)∏_{p inert}(1−p⁻²). Consequently log Z B(Z)² tends to (3/2)e^(−γ)L(1,χ)∏_{p inert}(1−p⁻²). Removing 2 multiplies the squared product by four. Combining the inert Euler factors with (1−a_p)/(1−1/p)² and simplifying yields

    L*_k = (3π/(2√3)) e^(−γ)
           × ∏_{p≥5, p≡2 mod 3} [1 + 2/(p²(p−1))]
           × ∏_{p≥5, p≡2 mod 3, p|k−2} [(1−1/p+1/p²)/(1−2/p+2/p²)].

The infinite product converges rapidly (log tail bounded by 2/N² for N≥2, by comparison with the sum of 4/n³). Thus the dependence on k is only through the inert prime divisors ≥5 of k−2.

Numerical approximations from the replay script with prime cutoff 1,000,000 (ordinary floating-point, not interval-certified):

| k | Version 2 coefficient 1/(2L_k) | Improved coefficient 1/(2L*_k) | Ratio |
|---:|---:|---:|---:|
| 3 | 0.286445385 | 0.320119862 | 1.117559852 |
| 34 | 0.286445385 | 0.320119862 | 1.117559852 |
| 57 | 0.178232684 | 0.235798285 | 1.322980050 |

These are lower bounds, not estimates of the actual limsup. For k=57 the improvement is about 32.3%. The two exceptional primes 5 and 11, omitted in version 2, are now included.

## 5. Reproducibility and review boundary

[Replay script](audit-exact-valuation-cover.py) was executed in Python 3 in this session. It passed 441 order-prime combinations (all k=3,…,65 and seven primes 5,11,17,23,29,41,47), checking the entire residue image mod p², sharp adversarial distributions and exact uniform covering maxima, plus 1,323 finite-set minimax checks. The same script evaluates both constants using the classical Mertens/Euler-product formula. Computation supports the finite arguments but does not prove their generality or the analytic estimates.

Closest prior art remains Kalmynin–Konyagin, [A polynomial analogue of Jacobsthal function](https://arxiv.org/html/2302.00459v2), and Dietmann et al., [Longer gaps between values of binary quadratic forms](https://doi.org/10.1093/imrn/rnac130). In particular, the former already uses maximal finite-field fibers in polynomial sieving. The precise valuation-one minimax theorem (including the product sharpness), distinction between worst-case and uniform density, and resulting explicit constant are the specific contributions proposed for independent review. It is not established whether any of them are known or routine consequences of prior work. No universality conclusion, novelty, priority, journal acceptance, Lean kernel check or registry ID is claimed.

[Public review request](https://github.com/Svyable/eponym/issues/17). Palomar requires a complete kernel-verified proof of the advertised theorem, not just supporting lemmas. The written analytic result is not yet formalized.

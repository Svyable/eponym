# Inert-prime prefix obstruction

Working handle, not an eponym or priority claim. Continuation of the [polygonal gap fence](polygonal-gap-fence.md), applied to the unlisted triple (5,3,57) in [OEIS A255916](https://oeis.org/A255916) and [upstream issue #9678](https://github.com/google-deepmind/formal-conjectures/issues/9678). AI-assisted written argument and executed computational experiment; the Lean candidate is not kernel verified.

## Exact binary reduction

For r≥0, r=P_5(z)+P_3(x) with z∈Z and x≥0 iff every prime p≡2 (mod 3) occurs with even exponent in 6r+1.

Forward: write a=3z−x−1 and b=2x+1. Then
6r+1=a²+ab+b². If p≡2 mod 3 divides this norm, both a and b vanish mod p: otherwise b is invertible, t=a/b obeys t²+t+1=0, hence t³=1 and t≠1. This contradicts 3∤p−1; if b=0 then a=0 as well. Thus p² divides the norm, and repeated division gives even valuation.

Reverse: the classical Eisenstein norm theorem (e.g. [Trifković, Algebraic Theory of Quadratic Numbers, §1.4](https://pi.math.cornell.edu/~hatcher/TN/Algebraic%20Theory%20of%20Quadratic%20Numbers%2C%20Trifkovic%2C%202013.pdf#page=31)) says that every positive integer with these even inert valuations has the form a²+ab+b². Since 6r+1 is odd, at least one coordinate is odd, so swap them if necessary to make b odd. Then u=2a+b and v=b are odd, and u²+3v²=4(6r+1). Reduction mod 3 gives u²≡1, hence the sign of u can be chosen to make u≡−1 mod 6; the sign of v independently makes v positive. Set z=(u+1)/6 and x=(v−1)/2. These are valid indices and the completed-square identity gives r=P_5(z)+P_3(x).

Consequently the original universality problem is exactly: for every n≥0, some y≥0 with P_57(y)≤n makes 6(n−P_57(y))+1 an Eisenstein norm. This preserves the nonnegative third index rather than replacing it by a generalized polygonal index.

## The fixed-prefix strategy cannot succeed

**Proposition (written proof):** For every Y≥0 there are infinitely many n for which no representation exists with 0≤y≤Y. This holds with any fixed integer-valued nonnegative shift sequence P(y) in place of P_57(y).

Choose distinct primes p_y≥5, p_y≡2 mod 3, one for each y=0,…,Y. There are infinitely many such primes (the elementary Euclidean argument uses 3 times the product of any proposed finite list minus 1). Impose
6(n−P(y))+1 ≡ p_y (mod p_y²).
Since gcd(6,p_y)=1, each condition is one residue class for n mod p_y². The Chinese remainder theorem supplies an entire progression with positive modulus, and arbitrarily large positive members have n≥max P(y). Every such residual has p_y-adic valuation exactly one, so none is a binary sum by the forward norm implication.

This does not refute the triple's universality: y can grow with n. It rigorously rules out any proof that only uses a fixed finite list of third summands, even if that list is very large. For the general finite-list variant replace the interval by the chosen finite set. It is important that the two-variable form has inert primes and the shift coefficients allow CRT.

For a concrete CRT instance Y=4, choose primes 5,11,17,23,29. The progression starts at n=202180260809 modulo 388933086025 and excludes y=0,…,4. These values were independently constructed and checked in Python.

## Executed scan: 0 through 100,000,000 inclusive

The C++ program [scan-57.cpp](scan-57.cpp) was compiled with g++ -std=c++17 -O3 and executed with argument 100000000. It marks the exact binary sumset by enumerating both signed pentagonal rays and the nonnegative triangular ray. Each new y filters the previous missing list. All summands are nonnegative, the rays increase, and the scan only needs to run until the missing list is empty; it covers the entire finite interval, not a sample.

| Maximum y | Remaining uncovered |
|---:|---:|
| 0 | 57189887 |
| 1 | 31709495 |
| 2 | 17094819 |
| 4 | 4680489 |
| 8 | 450103 |
| 10 | 126749 |
| 20 | 258 |
| 27 | 9 |
| 30 | 2 |
| 31 | 1 |
| 32 | 0 |

The unique remaining n at y≤31 is 62835344. A separate Python factorization and witness search found P_5(-3671)=20216197, P_3(9229)=42591835, P_57(32)=27312. They sum to 62835344.

For each y=0,…,31, the following prime (in order) has valuation exactly one in 6(62835344−P_57(y))+1:
5,71,11,17,311,5,17,479,18041,71,5,107,1721,11,53,383,23,2411,23,257,5,1481,17981,17,11,5,5717,1181,353,1409,5,41.
The dependency-free [verify-57.py](verify-57.py) checks primality by trial division and these divisibilities, and checks the witness and CRT example. This finite prime certificate gives a written proof of the minimum index 32 independently of the large scan.

## Formalization status

[Candidate Lean source, pinned commit](https://github.com/Svyable/formal-conjectures/blob/dccdd2d7220ba4681967d8b19e64cb9476deba7d/FormalConjectures/OEIS/255916.lean), [fork PR #11](https://github.com/Svyable/formal-conjectures/pull/11): inert_norm_dvd_sq, pentagonal_triangular_inert_obstruction, witness_57_requires_index_32, witness_57_index_32. It uses the actual polygonal definitions, with an inert-prime certificate for the finite witness; no new sorry. Lean/Lake unavailable locally, so compilation and axiom audit are pending. The CRT proposition and the reverse norm implication are written arguments, not claimed Lean-proved. The 100-million scan is finite evidence only. No resolution, priority, or novelty claim.

## Next mathematical boundary

A genuine universality proof must locate an admissible Eisenstein norm among the growing, quadratically spaced values 6(n−P_57(y))+1. A mere local congruence check or any constant upper bound for y is insufficient. A possible route is a uniform representation theorem for the corresponding ternary lattice coset with a one-sided third coordinate; any sign-changing or genus argument must verify that exact coset and sign restriction. Classical norm characterization is not itself such a theorem.

## Quantitative follow-up

[Logarithmic obstructions to bounded-index polygonal representations](logarithmic-polygonal-obstruction.md) strengthens the fixed-prefix result: for each fixed third order k≥3, there are targets of size at most exp(O_k(Y)) that defeat every third index up to Y. Written proof and finite certificate replay; independent recognition and Lean verification pending.

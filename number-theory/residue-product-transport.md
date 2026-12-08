# Residue-constrained multiplicative exceptional-set transport

2026-12-07. Research candidate, written proof (not Lean-checked or independently refereed). AI assistance: ChatGPT GPT-6.2. No priority claim. Builds on the known RH semiprime treatment of Erdős #462, not a new claim to solve that problem.

## Theorem candidate (uniform product residue, any fixed number of factors)

Fix integer k >= 2. Put X=x^(1/k). There exist constants A_k,c_k,C_k,d_k>0 such that for all sufficiently large real x, every positive integer m <= X/(log X)^3, every reduced residue b modulo m, and every real h with

    A_k phi(m) (log X)^2 <= h <= d_k X,

the interval (x, x+C_k X^(k-1) h] contains at least

    c_k X^(k-1) h / (phi(m) (log X)^k)

distinct squarefree integers congruent to b modulo m, each a product of exactly k primes, all of size comparable to X (constants depend only on k). This uses Dirichlet GRH. The group for m=1 is trivial. The bounds and large-x threshold are uniform in m,b,h.

At h=A_k phi(m) log^2 X, this gives >>_k X^(k-1)/(log X)^(k-2) products, in a window of length O_k(phi(m) x^(1-1/k) log^2 x). Their contribution to the least-prime-factor sum is >>_k h/(phi(m) log^k X). Thus for k=2 the weighted mass is bounded below by an absolute positive constant in every such window, even after restricting the product to ANY reduced residue class, with linear rather than quadratic totient dependence in the window length. For general fixed k, choose h=A_k phi(m) log^k X to obtain a positive constant mass, provided the upper bound on h holds (e.g. m <= X/log^(k+1) X). For m=1 and k=2 this recovers the known composite form of #462, not priority.

## Analytic input (published, precisely checked)

Goldston and Yildirim, Primes in Short Segments of Arithmetic Progressions, Canadian J. Math. 50 (1998), 563–580, equations (1.1) and (1.4), https://doi.org/10.4153/CJM-1998-031-9, cite Prachar's GRH bound:

    sum_{a mod m reduced} integral_Y^{2Y} |psi(t+h;m,a)-psi(t;m,a)-h/phi(m)|^2 dt
        << h Y log^2(mY),

for 1<=m,h<=Y, Y>=2. Importantly this is the TOTAL variance, not a bound for each class separately. For a compact interval [uX,vX] with fixed 0<u<v, cover it by O_{u,v}(1) dyadic intervals and take h<=uX/2, m<=uX/2. The same bound is O_{u,v}(h X log^2 X). These hypotheses hold uniformly in the theorem for small enough d_k and sufficiently large X.

The proof uses the total variance after averaging the residue label uniformly. For independent t with density at most K/X supported in such an interval, and a uniform reduced residue a, Chebyshev gives

    Pr( |psi(t+h;m,a)-psi(t;m,a)-h/phi(m)| > h/(2phi(m)) )
        <<_{u,v,K} phi(m) log^2 X / h.

For prime powers with exponent >=2, let R(t,a) be their nonnegative von Mangoldt mass in the window and residue. Summing over reduced residues and integrating in t bounds this by h times the total prime-power mass up to (v+d_k)X, which is O_k(h sqrt(X) log^2 X) by elementary counting (at most sqrt(Y)+log(Y)*Y^(1/3) powers up to Y, each weight <=log Y). Hence

    E R(t,a) <<_k h log^2 X / (phi(m) sqrt X),
    Pr(R(t,a)>h/(4phi(m))) <<_k log^2 X/sqrt X.

Outside the union of the two bad events, the number of primes in (t,t+h] in class a is at least h/(4phi(m) log((v+d_k)X)). This argument does not replace prime powers with primes without an error bound.

## Transport and incidence proof

Choose r_i=2^(i-(k+1)/2), i=1,...,k, so their product is 1. Fix eps=1/(100k). Choose independent t_i uniformly from I_i=[r_i X,(1+eps)r_i X] for i<k; set t_k=x/(t_1...t_(k-1)). All t_i lie in fixed comparable-scale intervals; t_k lies in [r_k X/(1+eps)^(k-1),r_k X]. The supports are separated by positive multiples of X, and thus the intervals (t_i,t_i+h] are pairwise disjoint for sufficiently small d_k. All prime factors will be ordered, positive and distinct.

Every t_i has density O_k(1/X). For t_k this follows by conditioning on t_2,...,t_(k-1) (empty when k=2): the map t_1 -> t_k has absolute derivative t_k/t_1 bounded above and below by positive k-dependent constants. Change of variables proves the density bound.

Independently of t, sample a_1,...,a_(k-1) uniformly and independently in G=(Z/mZ)^*, and set a_k=b/(a_1...a_(k-1)). Each a_i is marginally uniform in G, including a_k. No independence between the completed labels is claimed or needed. Apply the preceding prime-supply estimate to each marginal (t_i,a_i), then union bound. For A_k sufficiently large and X sufficiently large the probability all k windows are good is >=1/2.

Integrate over the unnormalized box I_1 x ... x I_(k-1) (volume V~_k X^(k-1)) and sum over the phi(m)^(k-1) free residue labels. At least half the total measure consists of good configurations. Each such configuration has >= (c h/(phi(m) log X))^k ordered prime tuples with p_i in (t_i,t_i+h], p_i=a_i mod m. Thus the incidence mass is >= c'_k X^(k-1) phi(m)^(k-1) (h/(phi(m) log X))^k.

Each tuple fixes all its labels uniquely and each of its first k-1 coordinates restricts t_i to [p_i-h,p_i), so it contributes at most h^(k-1) to that mass, regardless of the last constraint. Divide to obtain >= c''_k X^(k-1)h/(phi(m) log^k X) distinct tuples. Unique factorization plus strict ordering makes the product map injective. Their products exceed x=prod t_i; since h<=d_k X, telescoping the product difference gives

    0 < prod p_i - x <= k h (max_i(r_i(1+eps)+d_k) X)^(k-1).

All products have class b. This proves the stated theorem with an appropriate C_k. Weight p_min/n >= c'''_k X^(1-k) gives the weighted assertion.

## Stronger control when each factor label is fixed

For any prescribed reduced a_1,...,a_k, use the same geometric construction without averaging labels. The per-label variance is bounded by total variance, giving bad probability O_k(phi(m)^2 log^2 X/h); the analogous prime-power error is O_k(phi(m) log^2 X/sqrt X). For m<=X^(1/4) and A_k phi(m)^2 log^2 X<=h<=d_k X, the same proof yields >= c_k X^(k-1) h/(phi(m)^k log^k X) distinct products with the specified label vector. This is separate from the sharper product-class theorem; replacing the averaged label argument by an individual label while keeping the linear totient threshold is not justified.

## Novelty and scope guard

- Original #462 composite result is already claimed, including explicit constants and Lean development: https://hexagonmath.org/2611.00808v1 and https://delphi.science/r/palomar/PALOMAR-2026-12-04-000094 . Ryota Mori and other independent treatments precede this note. Credit the known hyperbola method. The contribution here is a written extension to arbitrary fixed k, product residue classes, growing moduli and linear totient window scale; no exhaustive novelty search or first-proof claim.
- This is not a bound on prime tuples at fixed differences, not a proof of twin primes, and does not need pair correlation or nonabelian GRH. It is a lower bound, not an asymptotic. It does not prove any new numbered Erdős problem by itself.
- The upstream RH/Dirichlet GRH proof is https://github.com/leanprover-community/riemann-hypothesis . We have not replayed that dependency or the Prachar analytic theorem in Lean. Keep the implication conditional on that input in formal statements until certified.
- Next formalization: separate a general finite-group marginal-completion lemma, pushforward-density lemma, incidence double-counting lemma, prime-power removal, and the imported analytic bound. Explicit constants require a quantitative Prachar estimate and numerical optimization of the box. The principal source equation was inspected in the publisher PDF.

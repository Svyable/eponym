# Two-sided semiprime shell smoothing

2026-12-07. Written candidate proof under Dirichlet GRH. AI assistance: ChatGPT GPT-6.2. No independent review, Lean check, or priority claim. This extends the previous lower-bound research direction, not a new solution claim for Erdős 462.

## Statement

Let x=PQ, P tend to infinity, Q>=5P, 1<=m<=P/10, b a reduced residue modulo m, and 0<H=o(x). Put phi=phi(m), L=log(mP), lambda=phi Q L^2/H. Assume lambda tends to zero. Uniformly in those parameters,

    N_b = #{ p,q prime: P<=p<=2P, x<pq<=x+H, pq=b mod m }
        = H log(2)/(phi log P log Q) * (1+O(E)),

where E=lambda^(1/3)+log(P)/P^(1/4)+1/log(P). Here and below inequalities/asymptotics are meant along parameter families satisfying the hypotheses, with absolute implicit constants. In particular, the larger logarithm log x is not needed in the scale threshold. The prime factors are ordered and distinct (q>=Q/2>2P), so the tuple count equals the number of integers. For any nonempty subset B of reduced classes, sum this uniform formula to obtain N_B=(|B|/phi) times the unrestricted main term, with the same relative error. This is equidistribution for composite products, not for primes.

## Analytic input

Goldston and Yildirim, Primes in Short Segments of Arithmetic Progressions, Canadian J. Math. 50 (1998), 563–580, equations (1.1)–(1.4), https://doi.org/10.4153/CJM-1998-031-9. First page inspected. Prachar's GRH bound is the TOTAL variance sum over reduced a of integral_Y^{2Y} (psi(t+h;m,a)-psi(t;m,a)-h/phi)^2 dt << hY log^2(mY), for Y>=2, 1<=m,h<=Y.

On a fixed comparable-scale compact interval J at scale T (for example [T/4,4T]), cover by a bounded number of dyadic intervals. For h,m<=T/4 and h>=1 the same bound applies. Equip J with normalized Lebesgue measure, and reduced residues with uniform probability. Put F_psi=phi/h times the psi increment. Then ||F_psi-1||_2 <= D_T = C sqrt(phi log^2(mT)/h), uniformly. The same estimate up to a fixed constant applies to dt/t on J, after normalization.

To pass to prime-only weights theta, put R=F_psi-F_theta>=0. Since R<=F_psi, E R^2<=E R F_psi <= E R + ||R||_2 D_T. By exchanging the integral and finite sum over higher prime powers, E R << log^2(T)/sqrt(T): their von Mangoldt mass up to 5T is O(sqrt(T) log^2 T) by elementary counting, and each power contributes to a set of t of length at most h. Thus ||R||_2 <= D_T + sqrt(E R), solving the quadratic inequality. Consequently

    ||F_theta-1||_2 << sqrt(phi log^2(mT)/h) + log(T)/T^(1/4).

This removes higher prime powers in the same averaged L2 norm; it does not need an individual-class bound.

## Smoothing and reciprocal transport

Set e=lambda^(1/3), h1=eH/Q, h2=eH/P. For large parameters these satisfy h_i>=1 and h1<=P/4, h2<=Q/4, since H=o(PQ). The normalized L2 errors for F1(t,a)=phi/h1 times theta increment at t, F2(s,c)=phi/h2 times theta increment at s are both O(e+log(P)/P^(1/4)). Indeed phi log^2(mP)/h1=lambda/e=e^2; the function log^2(mT)/T is decreasing for T>=P sufficiently large, so phi log^2(mQ)/h2<=lambda/e. Also log(T)/T^(1/4) decreases for sufficiently large T.

Define the smoothed weighted mass of a domain D in positive (t,s) coordinates as

    I(D)=1/phi^2 sum_{a reduced} integral_D F1(t,a) F2(s,b/a) dt ds.

For any rectangle in coordinates (t,u=ts), with t in [A,B] contained in [P/2,3P], u in [U,V] contained in [x/2,2x] and B/A bounded, the substitution ds=du/t gives

    I(D)=(V-U)/phi * (log(B/A)+O(d+d^2)),
    d=e+log(P)/P^(1/4).

Proof: for each u the second coordinate s=u/t is comparable to Q, and dt/t=-ds/s. The residue map a->b/a is a permutation. Each marginal has the preceding averaged L2 error (use a slightly enlarged fixed compact scale interval, e.g. [Q/6,4Q]; for large x the domains used below in fact lie in [Q/4,4Q]). Expand F1 F2=(1+E1)(1+E2). The two linear errors are bounded by Cauchy-Schwarz and bounded measure; the cross error is bounded by the product of the two L2 norms. This is uniform in u, even though the two factors are not independent. Integrate in u.

## Sharp shell sandwich

Let W=sum log(p)log(q) over the pairs counted by N_b. The smoothing representation assigns to each pair of primes the normalized uniform mass on [p-h1,p) times [q-h2,q), and exactly one summand a for pairs with product residue b. It follows by expanding the finite sums in I(D) that each pair contributes at most its weight, with equality when its whole box belongs to D up to null boundaries.

Take D_outer given by P-h1<=t<=2P and x-10eH<=ts<=x+H. Every desired pair has its whole backward box contained in D_outer: p<=2P, q<=(x+H)/P<=2Q, and pq-ts <= p h2+q h1<=4eH. Hence W<=I(D_outer).

Take D_inner given by P<=t<=2P-h1 and x<=ts<=x+H-10eH. For any contributing pair p in (t,t+h1], q in (s,s+h2], one has P<=p<=2P and pq>x; here t<=2P and s<=2Q, so pq-ts<=t h2+s h1+h1h2<=5eH for all sufficiently large parameters. Thus all contributing pairs are counted by W and I(D_inner)<=W. Both domains are nonempty for e sufficiently small and both are within the dyadic-cover ranges. The two main terms are H log(2)/phi * (1+O(e)), because h1/P=eH/x=o(e). Combining yields

    W = H log(2)/phi * (1+O(e+log(P)/P^(1/4))).

Every pair has log(p)=log P+O(1) and log(q)=log Q+O(1) uniformly, with Q>=5P. Divide by log P log Q to obtain N_b and E as stated.

## Consequences and guardrails

- P=x^alpha for fixed 0<alpha<1/2 gives a sharp asymptotic once H/(phi(m) x^(1-alpha) log^2 x) tends to infinity. Balanced subbands P=sqrt(x)/3 and Q=3sqrt(x) give the square-root scale with a diverging multiplier. At a fixed multiplier the error need not vanish; the earlier lower-bound theorem addresses that different endpoint.
- Any subset of reduced classes, even varying with x, inherits the asymptotic by summing the uniform relative error. No separate GRH for nonabelian fields or pair correlation conjecture is used.
- A fixed finite partition of [P,2P] and the same sandwich on each subinterval yields the limiting log-uniform smaller-prime distribution: for 1<=u<v<=2 fixed, the fraction with uP<=p<=vP tends to log(v/u)/log 2. By bounded continuous approximation, the mean of p/P tends to 1/log 2. Since p/(pq)=(p/x)(1+o(1)) uniformly, the sum of least-prime-factor weights over these semiprimes is asymptotic to H/(phi Q log P log Q). This is a local refinement of the weight in #462.
- Known related lower-bound work: https://hexagonmath.org/2611.00808v1 and https://www.erdosproblems.com/462 . This note claims no first proof. The analytic dependency and entire argument remain to be independently reviewed and formalized. No computation is claimed as proof of the infinite result.

# Erdős 385/463: two-sided logarithmic least-factor obstruction on prime-indexed inputs

2026-12-08. Written proof under Dirichlet GRH; elementary residue construction is unconditional. No Lean check, independent review or priority claim. AI assistance: ChatGPT GPT-6.2.

## Target specification

For n>=5 and composite m, let l(m) denote its least prime factor. #385 asks if F(n)=max_{m<n, composite}(m+l(m)) satisfies F(n)>n eventually and F(n)-n -> infinity. #463 asks for composite m>n with m-n -> infinity and m-n<l(m), uniformly for large n. A two-sided strict witness is composite m!=n satisfying 0<|m-n|<l(m). For every fixed 0<epsilon<1, under Dirichlet GRH, each sufficiently large dyadic interval [X,2X] contains X^(1-o(1)) integers n with n-1 prime and no two-sided strict witness with l(m)<=(1-epsilon)log n. A separate family with n+1 prime obeys the same bound. This does not assert both adjacent integers are prime, or that no larger-factor witness exists. In the absence of the adjacent-prime condition the same lower bound follows unconditionally.

Prior work: https://hexagonmath.org/2611.01517v2 (Meng Tong, 2026-12-01) gives nearly optimal almost-all bounds, not uniform results; https://www.erdosproblemaday.com/report/385 gives exact rough-number and semiprime quotient criteria. https://google-deepmind.github.io/formal-conjectures/src/FormalConjectures/ErdosProblems/%C2%AB385%C2%BB/ pins the formal target. This note supplies a family of inputs excluding a restricted witness strategy rather than a solution or an improved estimate on F itself.

## Local CRT obstruction

For B>=5 let M=prod_{p<=B} p. Impose n=0 mod 6. For each prime 5<=p<=B, independently prescribe n mod p in the set R_p consisting of 0 and every integer r with 1<=r<p, r even, p-r divisible by 3. Each such nonzero r satisfies 2<=r<=p-3. In particular R_p omits both 1 and p-1. Its size is at least 1+floor((p-1)/6)>=(p-1)/6. The modulus 6 constraints are R_2=R_3={0}.

If l(m)=p<=B and 0<|m-n|<p, m must be one of the two nearest strictly distinct multiples of p. When n=0 mod p, no such m exists. Otherwise its distance below n is r or its distance above n is p-r. The first multiple n-r is divisible by 2 and the second n+(p-r) is divisible by 3. Since p>3, neither can have least prime factor p. For p=2,3 the zero residue already excludes a strict witness. Thus every admissible residue gives two-sided obstruction. Both n-1 and n+1 are coprime to M, because all residues avoid +/-1.

Let R be the combined residue set via CRT. For either shift s=+1 or -1, the set A=R+s is a subset of the reduced residues modulo M, and alpha=|A|/phi(M)=|R|/phi(M)>=6^(-pi(B)) (the local fraction at 2 is 1, at 3 is 1/2). By the prime number theorem, log M=(1+o(1))B, and -log alpha=O(B/log B).

## Aggregate character filter

For any subset A of G=(Z/MZ)^*, let c_chi=(1/phi(M)) sum_{a in A} conjugate(chi(a)). Orthogonality gives 1_A(v)=sum_chi c_chi chi(v) for every integer v, with both sides zero on nonunits. Parseval gives sum |c_chi|^2=alpha, and Cauchy-Schwarz gives sum |c_chi|<=sqrt(phi(M)*alpha). The principal coefficient is alpha.

The standard uniform GRH explicit-formula estimate psi(t,chi)=delta_chi*t+O(sqrt(t)log^2(Mt)) holds for t>=M, including imprimitive characters (the removed Euler factors contribute O(log M log t)). Reference: https://academic.oup.com/qjmath/article/74/4/1505/7240642, explicit corollary for character sums assuming GRH. Hence for t comparable to X,

    sum_{X<v<=2X, v mod M in A} Lambda(v)
      = alpha X + O(sqrt(phi(M)*alpha*X) log^2(MX)).

Higher prime powers contribute O(sqrt(X)log^2 X) in total, so the prime-only weighted sum has the same asymptotic whenever both errors are o(alpha X).

Choose B=(1-epsilon/2)log X. Then M=X^(1-epsilon/2+o(1)), alpha=X^(-o(1)), and the relative character error is O(sqrt(phi(M)/(alpha X))*log^2 X)=X^(-epsilon/4+o(1)). The prime-power error is also o(alpha X). The number of primes v in the shifted interval (X+s,2X+s] in A is (1+o(1))*alpha X/log X = X^(1-o(1)), since the same difference estimate applies at shifted endpoints and log v=log X+O(1). Put n=v-s. For large X, B>=(1-epsilon)log n on [X,2X]. This proves the claim for n-1 prime (s=-1) and separately n+1 prime (s=1). Without requiring primality, periodic counting gives |R|(X/M+O(1)) = X^(1-o(1)), since X/M tends to infinity and phi(M)/M=X^(-o(1)) (e.g. product of 1-1/p is at least 2^(-pi(B))).

The important difference from taking n=0 mod M is that the CRT family has relative density exp(-o(B)). The generic GRH least-prime-in-one-progression scale is quadratic in M, whereas aggregate Fourier filtering reaches X=M^(1+o(1)) at this entropy scale. This is a sufficient bound, not a sharp maximum for the least witness factor. B>(1+epsilon)log X is beyond the present generic estimate.

## Exact local replay

Python 3, no dependencies. Exhaust all CRT residues for B=5,7,11,13 and independently test both directions using trial division at n=2M+a. This verifies small instances, not the analytic theorem.

```python
from math import prod, gcd, isqrt
P=[2,3,5,7,11,13]
def allowed(p):
    return [0] if p<=3 else [0]+[
        r for r in range(1,p) if r%2==0 and (p-r)%3==0]
def spf(n):
    for d in range(2,isqrt(n)+1):
        if n%d==0: return d
    return n
for B,M0,c0 in [(5,30,2),(7,210,4),(11,2310,12),(13,30030,36)]:
    ps=[p for p in P if p<=B]; M=prod(ps)
    rs=[a for a in range(M) if all(a%p in allowed(p) for p in ps)]
    assert (M,len(rs))==(M0,c0)
    assert len(rs)==prod(len(allowed(p)) for p in ps)
    for a in rs:
        assert gcd(a-1,M)==gcd(a+1,M)==1
        n=2*M+a
        for r in range(1,B):
            for m in [n-r,n+r]:
                q=spf(m)
                assert not(q<m and r<q<=B),(n,m,q)
    print(B,M,len(rs))
```

Executed locally 2026-12-08: outputs (5,30,2), (7,210,4), (11,2310,12), (13,30030,36), no assertion failures.

## Next missing lemma

The uniform theorem still requires finding a strict witness with a factor above the blocked range, including on this explicit high-entropy CRT family. Prior two-sided shell smoothing at scale sqrt(n) log^2 n does not reach the required sub-factor scale. Investigate reciprocal quotient primality at growing p, or exploit rough composites with three or more factors. Do not claim that GRH alone has already provided the required prime-pair correlation. The obstruction is not an independence result or counterexample to #385/#463. No Lean kernel check or comprehensive priority search has been completed.

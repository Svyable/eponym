from collections import Counter, defaultdict
from fractions import Fraction
from math import isqrt, exp, pi, sqrt, prod

def f(k,y):
    return ((k-2)*y*y-(k-4)*y)//2

def best_cover(counts,p):
    totals=Counter()
    for v,w in counts.items(): totals[v%p]+=w
    return max(totals[r]-counts.get(r+p*j,0) for r in range(p) for j in range(p))

cases=0
for k in range(3,66):
    for p in (5,11,17,23,29,41,47):
        q=p*p
        fibers=Counter(f(k,y)%q for y in range(q))
        groups=defaultdict(list)
        for v in fibers: groups[v%p].append(v)
        if (k-2)%p:
            assert sorted(map(len,groups.values())) == [1]+[p]*((p-1)//2)
            assert sorted(fibers.values()) == [2]*(p*(p-1)//2)+[p]
            hard={v:(p-1 if len(groups[v%p])==1 else 1) for v in fibers}
            minimax=Fraction(2,p+2)
            periodic=Fraction(2*(p-1),q)
        else:
            assert len(fibers)==q and set(fibers.values())=={1}
            hard={v:1 for v in fibers}
            minimax=periodic=Fraction(p-1,q)
        assert Fraction(best_cover(fibers,p),q)==periodic
        assert Fraction(best_cover(hard,p),sum(hard.values()))==minimax
        for S in [range(2*p+3),range(0,q,7),[0,1,p,p+1,q+1]]:
            counts=Counter(f(k,y)%q for y in S)
            assert Fraction(best_cover(counts,p),len(S))>=minimax
        cases+=1
print('PASS:',cases,'order-prime pairs,',3*cases,'finite-set minimax checks')

N=1_000_000
s=bytearray(b'\1')*(N+1);s[:2]=b'\0\0'
for p in range(2,isqrt(N)+1):
    if s[p]: s[p*p::p]=b'\0'*((N-p*p)//p+1)
ps=[p for p in range(2,N+1) if s[p] and p%3==2]
base=6*exp(-0.5772156649015329)*pi/(3*sqrt(3))*prod(1-1/p**2 for p in ps)
for k in (3,34,57):
    old=new=base
    for p in ps[1:]:
        q=(1-1/p)**2
        old*= (1 if (k-2)%p==0 else 1-2*(p-1)/(p*(p+1)))/q
        new*= (1-(p-1)/p**2 if (k-2)%p==0 else 1-2*(p-1)/p**2)/q
    print(f'k={k}: old L={old:.9f}; improved L={new:.9f}; old coefficient={1/(2*old):.9f}; new coefficient={1/(2*new):.9f}; ratio={old/new:.9f}')

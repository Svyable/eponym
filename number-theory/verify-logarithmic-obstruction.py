"""Finite certificate generator and replay for k=57. No asymptotic claim from these tests."""
from collections import defaultdict, Counter
from math import isqrt, log

def p57(y): return (55*y*y-53*y)//2

def primes_up_to(n):
    s=bytearray(b'\1')*(n+1); s[:2]=b'\0\0'
    for p in range(2,isqrt(n)+1):
        if s[p]: s[p*p::p]=b'\0'*((n-p*p)//p+1)
    return [p for p in range(5,n+1) if s[p] and p%3==2 and p!=5 and p!=11]

def crt(a,m,b,q):
    return a+m*((b-a)*pow(m,-1,q)%q),m*q

def construct(Y):
    ps=primes_up_to(max(100,4*Y*Y)); remain=list(range(Y+1)); a,M=0,1; cert=[]
    for p in ps:
        if p>isqrt(Y): break
        q=p*p; inv=pow(6,-1,q); groups=defaultdict(Counter)
        for y in remain:
            v=(p57(y)-inv)%q
            groups[v%p][v//p]+=1
        if not groups: break
        choices=[]
        for r,c in groups.items():
            j=min(range(p),key=lambda j:c[j]); choices.append((sum(c.values())-c[j],r+j*p))
        covered,b=max(choices)
        if covered:
            a,M=crt(a,M,b,q); cert.append((p,b))
            remain=[y for y in remain if (v:=6*(b-p57(y))+1)%p or v%q==0]
    left=len(remain); cleanup=[p for p in ps if p>Y]
    assert len(cleanup)>=left
    for y,p in zip(remain,cleanup):
        q=p*p; b=(p57(y)+(p-1)*pow(6,-1,q))%q
        a,M=crt(a,M,b,q); cert.append((p,b))
    n=a+max(0,(p57(Y)+Y*Y+1-a+M-1)//M)*M
    assert n>=p57(Y)+Y*Y+1
    for y in range(Y+1):
        r=6*(n-p57(y))+1
        assert any(r%p==0 and r%(p*p)!=0 for p,b in cert)
    assert all(n%(p*p)==b for p,b in cert)
    naive=2*sum(log(p) for p in ps[:Y+1])
    return left,len(cert),log(M),naive

if __name__=='__main__':
    for Y in [32,100,256,512,1024]:
        print(Y,*construct(Y),flush=True)

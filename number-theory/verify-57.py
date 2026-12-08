from math import isqrt

def p(m, x):
    return ((m-2)*x*x-(m-4)*x)//2

def prime(q):
    return q >= 2 and all(q%d for d in range(2,isqrt(q)+1))

n=62835344
primes=[5,71,11,17,311,5,17,479,18041,71,5,107,1721,11,53,383,
        23,2411,23,257,5,1481,17981,17,11,5,5717,1181,353,1409,5,41]
for y,q in enumerate(primes):
    r=n-p(57,y)
    v=6*r+1
    assert r>=0 and prime(q) and q%3==2 and v%q==0 and v%(q*q)!=0
assert p(5,-3671)+p(3,9229)+p(57,32)==n
a,M=202180260809,388933086025
for y,q in enumerate([5,11,17,23,29]):
    assert M%(q*q)==0 and (6*(a-p(57,y))+1)%(q*q)==q
print("PASS: 32 inert-prime certificates, attaining witness, CRT progression")

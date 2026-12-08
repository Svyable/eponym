"""Author-side exact sanity checks for the finite covering lemma, not a proof of the asymptotic."""
from collections import Counter
from fractions import Fraction

count = 0
for k in range(3, 66):
    for p in [5, 11, 17, 23, 29, 41, 47]:
        if (k - 2) % p == 0:
            continue
        def f(y):
            return ((k - 2)*y*y - (k - 4)*y)//2
        A = {(f(y) - pow(6, -1, p)) % p for y in range(p)}
        assert len(A) == (p + 1)//2
        for S in [list(range(2*p + 3)), list(range(0, p*p, 7)), [0, 1, p, p+1, p*p+1]]:
            counts = Counter((f(y) - pow(6, -1, p*p)) % (p*p) for y in S)
            sums = Counter()
            for v, c in counts.items():
                sums[v % p] += c
            best = max(sums[r] - counts[r+j*p] for r in A for j in range(p))
            assert best >= Fraction(2*(p-1)*len(S), p*(p+1))
            count += 1
print("PASS:", count, "finite image-size and weighted covering checks")

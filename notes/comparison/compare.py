"""Finite comparison of the determinant and coordinate-slicing tests.

The displayed recurrence is the elementary option from Chen v2, Sections 5–6.
This program compares arithmetic consequences of two different arguments.
It does not verify the underlying analytic estimates or optimize the recurrence.
"""
from fractions import Fraction as Q
from math import comb,ceil
from functools import lru_cache

def comps(d,k):
    if d==1:
        yield (k,)
    else:
        for i in range(k+1):
            for t in comps(d-1,k-i):
                yield (i,)+t

def even(x):
    return 2*ceil(x/2)

def system(d,k,s):
    """The pre-enlargement weight of A_s and the enlarged downset D_s."""
    selected = set()
    for a in comps(d+1,k):
        if a[0]==max(a) and a.count(a[0])<=s:
            selected.add(a[1:])
    unexpanded = sum(x[0] for x in selected)
    if s==d+1 or k%2==0:
        selected |= {a[1:] for a in comps(d+1,k) if sum(a[1:])<=(k+1)//2}
    return frozenset(selected), unexpanded

@lru_cache(None)
def slice_cost(P):
    w=sum(x[0] for x in P)
    height=max(x[-1] for x in P)
    if height==0:
        return 2
    if len(next(iter(P)))==1:
        return even(max(w+1,2*height))
    # The last section can be removed if it consists only of the constant.
    parts=[frozenset(y[:-1] for y in P if y[-1]==j) for j in range(height+1)]
    if len(parts[-1])==1:
        parts.pop()
    return max(even(w+1), sum(map(slice_cost,parts)))

def calculate(d,k,moment=slice_cost):
    qs=[Q(1,s*(s+1)) for s in range(1,d+1)]+[Q(1,d+1)]
    data=[system(d,k,s) for s in range(1,d+2)]
    w0=[a for P,a in data]
    ws=[sum(x[0] for x in P) for P,a in data]
    ts=[moment(P) for P,a in data]
    mean = lambda ar:sum(v*q for v,q in zip(ar,qs))
    A=(d+1)*mean(w0)
    assert A==sum(Q(k-max(x),d) for x in comps(d+1,k))
    b=comb(d+k,d)+Q(k-1,k)*A
    assert mean(ws)-mean(w0)==Q((k+1)//2,2 if k%2==0 else d+1)
    return (w0,ws,ts,mean(ts),(d+1)*even(mean(ts)),d+comb(d+k,d+1),A,b)

def quartic():
    # d = 4 physical variables. Sections 7.3–7.4, equations (20)–(22).
    def common_or_zero(n, first, parameter):
        if first > n:
            return 2
        return even(max(2*n+3-r-Q(2*parameter, r) for r in range(first,n+1)))
    extra = 4
    for n in (2,3,4):
        w = n+2+comb(n-1,2)
        extra = max(even(w+1),extra+common_or_zero(n-1,2,n-1))
    t0, t1, t2 = common_or_zero(4,1,3), 10, extra
    lam = Q(3,5)
    y = (1-lam)*t0 + (lam-Q(1,4))*t1 + Q(t2,4)
    assert (t0,t1,t2,y)==(6,10,14,Q(47,5))
    return 5*even(y)


def main():
    if not __debug__:
        raise RuntimeError("Run with assertions enabled.")
    print("Four physical variables and five vertices")
    print("k | pre-enlargement weights | enlarged weights | slice moments | mean | L | p* | A | B_note")
    for k in range(3,13):
        row = calculate(4,k)
        print(k, *row, sep=" | ")
        pre, post, moments, weighted, total, critical, A, B = row
        if k==4:
            assert (A,B,total,critical)==(Q(115,4),Q(1465,16),60,60)
            assert quartic()==50
            print("Special quartic calculation (Section 7.3) gives", quartic())
        if k==11:
            assert pre == [300,412,448,448,448]
            assert post == [300,412,448,448,454]
            assert moments == [394,524,572,572,578]
            assert (weighted,total,critical,A,B)==(Q(2381,5),2390,3007,1840,Q(33415,11))
        if k==12:
            assert (total,critical,A,B)==(3400,4372,Q(10795,4),Q(206105,48))
    print("All finite checks passed.")


if __name__ == "__main__":
    main()

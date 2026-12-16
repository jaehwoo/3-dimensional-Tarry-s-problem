"""Exact finite checks for Tarry_Higher_Dimensions.tex. Python >= 3.9."""
import csv
from collections import Counter, defaultdict
from fractions import Fraction as Q
from math import ceil, comb
from pathlib import Path


def data(d, k):
    D = comb(k + d, d)
    chi = comb(k + d, d + 1)
    assert (d + 1) * chi == k * D
    S = sum(
        (-1)**(j + 1) * comb(d + 1, j) * comb(k - j * m + d, d)
        for m in range(1, k + 1)
        for j in range(1, min(k // m, d + 1) + 1)
    )
    A = Q(k * D - S, d)
    B = D + Q(k - 1, k) * A
    return D, chi, S, A, B, chi + d - B


def compositions(k, n):
    if n == 1:
        yield (k,)
        return
    for a in range(k + 1):
        for tail in compositions(k - a, n - 1):
            yield (a,) + tail


def check_slots(d, k):
    # For each tied vertex the squared norm is the same. Conditional on
    # that vertex, the fraction of words with letter j in a fixed slot is
    # alpha[j] / r. All slots have the same distribution by permutation.
    counts = Counter()
    marginals = defaultdict(Q)
    total = 0
    for alpha in compositions(k, d + 1):
        maximum = max(alpha)
        vertices = [i for i, a in enumerate(alpha) if a == maximum]
        r = k - maximum
        counts[r] += 1
        total += maximum
        if r:
            for i in vertices:
                for j, a in enumerate(alpha):
                    if j != i:
                        marginals[r, i, j] += Q(a, r * len(vertices))
    D, _, S, A, *_ = data(d, k)
    assert S == total and D == sum(counts.values())
    assert d * A == sum(r * n for r, n in counts.items())
    assert counts[0] == d + 1
    for r, n in counts.items():
        if r:
            for i in range(d + 1):
                for j in range(d + 1):
                    if i != j:
                        assert marginals[r, i, j] == Q(n, d * (d + 1))
    return D


def exact_rank(columns):
    """Rank of columns stored as dictionaries with arbitrary tuple keys."""
    pivots = {}
    for col in columns:
        v = {key: Q(value) for key, value in col.items() if value}
        while v:
            lead = max(v)
            value = v[lead]
            if lead not in pivots:
                pivots[lead] = {key: a / value for key, a in v.items()}
                break
            for key, a in pivots[lead].items():
                v[key] = v.get(key, 0) - value * a
                if v[key] == 0:
                    del v[key]
    return len(pivots)


def check_orbit(d):
    # Monomials are sorted tuples of variable indices. Variable 0 is x_1.
    # Differentiate the full quartic and construct the upper affine columns,
    # independently of the pair count used in the proof.
    q = defaultdict(Q)
    q[(0,)] = 1
    for i in range(1, d):
        q[tuple(sorted([i, d-i]))] -= Q(1,2)
    F = defaultdict(Q)
    for m, a in q.items():
        for n, b in q.items():
            F[tuple(sorted(m+n))] += a*b
    orbit = {}
    for i in range(d):
        for j in range(i+1, d+1):
            col = defaultdict(Q)
            for m, a in F.items():
                if i in m:
                    mono = list(m)
                    mono.remove(i)
                    if j < d:
                        mono.append(j)
                    if mono:
                        col[tuple(sorted(mono))] += a*m.count(i)
            orbit[i,j] = col
    assert exact_rank([orbit[i,d] for i in range(d)]) == d
    rank = exact_rank(orbit.values())
    assert rank == (d+1)**2 // 4
    if d == 4:
        # Check Y, Z, U from the four-variable example.
        for u,v,sign in [((1,4),(0,3),1), ((2,4),(0,2),1), ((2,3),(1,2),-1)]:
            assert all(orbit[u].get(m,0) + sign*orbit[v].get(m,0) == 0
                       for m in set(orbit[u]) | set(orbit[v]))
    return rank


def main():
    if not __debug__:
        raise RuntimeError("Run without -O so that the assertions are checked.")
    path = Path(__file__).with_name("degrees.csv")
    entries = []
    with path.open("w", encoding="utf-8", newline="") as out:
        w = csv.writer(out)
        w.writerow(["dimension", "degree", "D", "chi", "p_star", "S", "A",
                    "B", "p_star_minus_B", "strict_test", "harmonic_bound"])
        for d in range(2, 9):
            h = sum(Q(1, j) for j in range(2, d + 2))
            cap = ceil(1 + d * d / h)
            failures = []
            for k in range(2, cap + 1):
                D, chi, S, A, B, gap = data(d, k)
                assert (B - chi) / D <= (d*d - (k-1)*h) / (d*(d+1))
                w.writerow([d, k, D, chi, chi+d, S, A, B, gap, gap > 0, cap])
                if gap <= 0:
                    failures.append(k)
            assert cap not in failures
            start = 1 + max(failures)
            assert failures == list(range(2, start))
            entries.append((start, cap))
            print(f"d = {d}   strict test from k = {start}   harmonic bound from k = {cap}")
    assert entries == [(4, 6), (8, 10), (12, 14), (16, 19), (21, 24), (26, 30), (32, 36)]
    assert data(4,11)[3::2] == (1840, Q(-338,11))
    assert data(4,12)[3::2] == (Q(10795,4), Q(3751,48))
    for k in (3, 4, 5, 11, 12, 13):
        D, chi, S, A, B, gap = data(4,k)
        print(f"d = 4   k = {k}   N = {D-1}   p* = {chi+4}   A = {A}   p*-B = {gap}")
    pairs = [(d, k) for d in range(2, 7) for k in range(2, 9)]
    pairs.extend([(3, 9), (4, 11), (4, 12), (4, 13)])
    total = sum(check_slots(*pair) for pair in pairs)
    print(f"Composition sums and diagonal slot marginals passed for {len(pairs)} pairs, {total} columns.")
    ranks = [check_orbit(d) for d in range(2, 13)]
    print("Direct orbit ranks for the quartic, d = 2 through 12:", ranks)
    for d in range(3, 51):
        for k in range(2, d+1):
            assert comb(k+d, d)-1 > comb(k+d, d+1)+d
    print("Band obstruction N > p* checked for 3 <= d <= 50, 2 <= k <= d.")
    print("These finite checks do not certify the analytic estimates.")


if __name__ == "__main__":
    main()

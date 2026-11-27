#!/usr/bin/env python3
"""Finite exact audit supporting the A395429 disproof.

The universal proof in A395429_REPORT.md is purely arithmetic and does not depend
on this finite scan.  This script independently checks the stronger collision
statement exactly for modest n: among 1^n,2^n,4^n,5^n,8^n some two leading
digits collide whenever n>1.
"""

def leading_digit_exact(x: int) -> int:
    while x >= 10:
        x //= 10
    return x

def collision_data(n: int):
    vals = {k: k**n for k in (1, 2, 4, 5, 8)}
    digs = {k: leading_digit_exact(v) for k, v in vals.items()}
    seen = {}
    for k, d in digs.items():
        if d in seen:
            return digs, (seen[d], k, d)
        seen[d] = k
    return digs, None

for n in range(2, 1001):
    digs, collision = collision_data(n)
    assert collision is not None, (n, digs)
print("PASS: exact integer audit found a leading-digit collision among k=1,2,4,5,8 for every n=2..1000")

# Boundary examples used in the proof's unique-factorization exclusion.
for n in range(2, 1001):
    x = 2**n
    # If the significand were exactly 2, x/(2) would be a power of ten.
    if x % 2 == 0:
        q = x // 2
        while q % 10 == 0:
            q //= 10
        assert q != 1
print("PASS: significand of 2^n is never exactly 2 for n=2..1000 (finite spot check)")

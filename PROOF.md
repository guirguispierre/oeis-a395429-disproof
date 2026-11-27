# A395429 Conjecture 1 — exact disproof

**Date:** 2026-11-27  
**Target:** OEIS A395429  
**Result:** Conjecture 1 is false. No integer `n > 1` satisfies `a(n) = 9`.

## Precise conjecture

A395429 defines `a(n)` as the least `k` such that the numbers `1^n, 2^n, ..., k^n` contain numbers with every leading digit from 1 through 9.

The entry states:

> Conjecture 1: There exists some integer `n > 1` satisfying `a(n) = 9`. Equivalently, for such `n`, the leading digits of `1^n, 2^n, ..., 9^n` are exactly the nine distinct values 1 through 9.

## Theorem

For every integer `n > 1`, two of the leading digits of

```text
1^n, 2^n, 4^n, 5^n, 8^n
```

are equal. Consequently the leading digits of `1^n, ..., 9^n` cannot be nine distinct values, and `a(n) ≠ 9` for every `n > 1`.

This is stronger than the disproof needed for Conjecture 1, since it uses only the five multiplicatively dependent bases `1,2,4,5,8`.

## Proof

For a positive integer `N`, write uniquely

```text
N = s(N) 10^e,    1 <= s(N) < 10,
```

with integer `e`. The leading digit of `N` is `floor(s(N))`.

Assume, for contradiction, that `n > 1` and the leading digits of `1^n, ..., 9^n` are all distinct. Put

```text
x = s(2^n),  z = s(5^n),  u = s(4^n),  v = s(8^n).
```

Since `1^n` already supplies leading digit 1, none of `x,z,u,v` can have leading digit 1.

### The 2–5 relation

Because `2^n 5^n = 10^n`, the significands satisfy

```text
x z = 10.                                                          (1)
```

Indeed, both significands lie strictly between 1 and 10 under the distinct-digit assumption (neither can have leading digit 1), so their product is a power of 10 lying strictly between 1 and 100; it must therefore be 10.

No leading digit of `x,z,u,v` is 1. Hence `x >= 2`, and `z >= 2`. By (1), `x <= 5`. Thus

```text
2 <= x <= 5.                                                       (2)
```

### Eliminating a middle range for `x^2`

Since `4^n=(2^n)^2`, the significand `u` is obtained by renormalizing `x^2` by a power of 10. If

```text
10 <= x^2 < 20,
```

then `u=x^2/10` lies in `[1,2)`, so `u` has leading digit 1, impossible. Therefore either `x^2<10` or `x^2>=20`.

Suppose `x^2>=20`. From (2), `x^2<=25`, hence

```text
u = x^2/10 in [2,2.5],
```

so `u` has leading digit 2. Also `x>4`, for otherwise `x^2<=16<20`; together with `x<=5` this gives

```text
2 <= z = 10/x < 2.5,
```

so `z` also has leading digit 2. That contradicts distinctness. Therefore

```text
x^2 < 10.                                                          (3)
```

### Eliminating a middle range for `x^3`

Similarly, `8^n=(2^n)^3`, so `v` is the renormalized significand of `x^3`. If

```text
10 <= x^3 < 20,
```

then `v=x^3/10` lies in `[1,2)`, again giving forbidden leading digit 1. Hence either `x^3<10` or `x^3>=20`.

#### Case 1: `x^3 < 10`

Because `x>1`, we have `x^2<x^3<10`. Also `x>=2`, so `x^2>=4`. If `x^2>=5`, then `x^3=x*x^2>=2*5=10`, contrary to the case hypothesis. Therefore

```text
4 <= x^2 < 5.
```

Thus `u=x^2` has leading digit 4.

Next, `z=10/x <= 5` because `x>=2`. If `x>=5/2`, then `x^3>=125/8>10`, contradiction; hence `x<5/2`, so `z>4`. Therefore `4<z<=5`. Since leading digit 4 is already taken by `u`, distinctness forces `z=5` exactly, hence `x=2`.

But `x=2` is impossible for `n>1`: it would mean `2^n=2·10^e`, or `2^(n-1)=10^e`. For `e=0` this forces `n=1`, and for `e>=1` the right side is divisible by 5 while the left side is not. So Case 1 is impossible.

#### Case 2: `x^3 >= 20`

First, `x>5/2`, for otherwise `x^3<=125/8<20`. Also `x<10/3`, for otherwise `x^2>=100/9>10`, contradicting (3). Therefore

```text
3 < z = 10/x < 4,
```

so `z` has leading digit 3.

From (3), `x^3=x*x^2<10x<100/3<100`. Since `x^3>=20`, the renormalized significand is

```text
v = x^3/10,
```

and initially `2<=v<4`. Leading digit 3 is already taken by `z`, so distinctness forces `v<3`; hence `2<=v<3`, and `v` has leading digit 2.

Finally, `x>5/2>2` and `x<10/3<4`. Thus the leading digit of `x` is either 2 or 3. But 2 is already the leading digit of `v=s(8^n)`, and 3 is already the leading digit of `z=s(5^n)`. This is another contradiction.

Both possible cases are impossible. Therefore the initial distinct-digit assumption is false. ∎

## Consequence for A395429

If `a(n)=9`, the nine numbers `1^n,...,9^n` must cover nine different leading digits, so their leading digits would have to be pairwise distinct. The theorem rules this out for every `n>1`. Hence:

```text
A395429 Conjecture 1 is false.
```

The proof says nothing about Conjecture 2 (uniform boundedness of `a(n)`), which remains open.

## Status/novelty audit

Verified facts:

- The local `oeisdata` snapshot used in this session (commit `091a90f51479669655f4e46343867ea2abd5d4ff`, dated 2026-11-27) still labels the existence of `n>1` with `a(n)=9` as “Conjecture 1”.
- A focused web search on 2026-11-27 for `"A395429" leading digits conjecture` and related phrases found the OEIS entry and neighboring entries, but no prior disproof or proof of Conjecture 1.
- The proof uses only elementary significand arithmetic, the multiplicative relations `4=2^2`, `8=2^3`, and `2·5=10`, and unique factorization.

Inference/limitations:

- This is a focused audit rather than a comprehensive literature review. The sequence is recent (June 2026); independent simultaneous discovery cannot be ruled out.
- The result is a new resolution of the specific OEIS conjecture, not a new general method.

## Exact finite audit

The universal proof requires no finite computation. As an independent consistency check, `verify_a395429.py` uses exact Python integer arithmetic to confirm the stronger collision statement for `n=2..1000` and to spot-check that the significand of `2^n` is not exactly 2 in that finite range.

Reproduce with:

```sh
python3 verify_a395429.py
```

Observed output:

```text
PASS: exact integer audit found a leading-digit collision among k=1,2,4,5,8 for every n=2..1000
PASS: significand of 2^n is never exactly 2 for n=2..1000 (finite spot check)
```

These finite checks are supporting evidence only; the theorem above is the actual proof.

## Remaining leads

- A395429 Conjecture 2 remains open: whether `a(n)` is uniformly bounded.
- It may be possible to strengthen the obstruction into sharp lower bounds on `a(n)` using joint distribution of significands, but that is separate from the present disproof.

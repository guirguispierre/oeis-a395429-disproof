# oeis-a395429-disproof

Elementary exact disproof of Conjecture 1 in [OEIS A395429](https://oeis.org/A395429).

## Result

Conjecture 1 claims that some integer `n > 1` satisfies `a(n) = 9`; equivalently, the leading digits of `1^n, 2^n, ..., 9^n` are exactly the nine distinct values `1` through `9`.

`PROOF.md` proves the stronger universal obstruction:

```text
for every integer n > 1, two of the leading digits of
1^n, 2^n, 4^n, 5^n, 8^n
are equal.
```

Therefore the first nine powers can never have nine distinct leading digits, so `a(n) != 9` for every `n > 1`. Conjecture 1 is false. The proof does not address Conjecture 2, uniform boundedness of `a(n)`, which remains open.

## Method

The proof uses only exact significand arithmetic and the multiplicative relations:

```text
2^n * 5^n = 10^n
4^n = (2^n)^2
8^n = (2^n)^3
```

No finite search, floating-point arithmetic, or probabilistic computation is part of the proof.

## Reproducibility audit

Run:

```sh
python3 verify.py
```

Observed output:

```text
PASS: exact integer audit found a leading-digit collision among k=1,2,4,5,8 for every n=2..1000
PASS: significand of 2^n is never exactly 2 for n=2..1000 (finite spot check)
```

These finite checks are only consistency audits; the general proof is in `PROOF.md`.

## Scope and novelty audit

As of November 27, 2026, the public OEIS entry still labels the existence claim as Conjecture 1. A focused web search found no prior resolution. This repository claims only resolution of that specific conjecture by elementary significand arithmetic, not a new general method. No OEIS editors or other external people have been contacted.

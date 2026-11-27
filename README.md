# oeis-a104857-proof

Proof of a greedy characterization of [OEIS A104857](https://oeis.org/A104857), the positive integers that cannot be represented as sums of distinct Lucas 3-step (tribonacci-Lucas) numbers.

## Result

Use the distinct positive Lucas 3-step values in increasing order:

```text
1, 3, 7, 11, 21, 39, 71, 131, ...
```

Starting with `n`, repeatedly subtract the largest such term **at least 7** that does not exceed the current remainder. Stop when the remainder is below 7.

The proof in `PROOF.md` establishes:

```text
n is representable as a sum of distinct Lucas 3-step numbers
if and only if the terminal greedy residue is 0, 1, 3, or 4.
```

Therefore the A104857 nonrepresentable positive integers are exactly the integers whose terminal greedy residue is

```text
2, 5, or 6.
```

This is an exact algorithmic membership characterization of A104857. It does not give a Beatty-type or otherwise closed nth-term formula, so it is only a partial analogue of the Wilson/Agol formula for A054770; the repository deliberately does not claim a full resolution of that broader request.

## Proof method

The argument is elementary and exact:

1. Two cumulative-sum inequalities bound what can be formed from initial segments of the weight sequence.
2. A minimum-excess lemma shows that if a subset of the terms below `w_m` has sum exceeding `w_m`, the excess is at least the smallest selected term.
3. A deletion argument turns that lemma into an exact-extraction lemma: every sufficiently large subset of lower terms contains a subcollection summing exactly to `w_m`.
4. Exact extraction proves that greedy descent preserves representability. Since the terminal residue is below 7, only the low terms 1 and 3 matter, giving the residue classification.

No probabilistic method, floating-point approximation, or finite search is used as a substitute for the proof.

## Reproducibility audit

Run:

```sh
python3 verify.py
```

Observed output:

```text
PASS: Lemma 3 base cases m=2,3,4 verified exhaustively
PASS: Lemmas 3 and 4 verified exhaustively for m=2..14
PASS: exact distinct-subset-sum bitset agrees with the greedy test for n=0..1000000
PASS: all 59 displayed A104857 terms reproduced exactly
```

The bitset computation is exact: bit `n` is set precisely when `n` is a sum of distinct sequence terms. The finite checks are reproducibility audits, while `PROOF.md` contains the general proof.

## Scope and novelty audit

As of November 27, 2026, the public OEIS entry still says that an equivalent of the A054770 formula is “wanted” for Lucas 3-step numbers. A focused web search found background work on Lucas-number completeness and representations, but no published greedy nonrepresentability criterion specifically for A104857. This repository claims only the exact membership characterization proved here, not a closed nth-term formula or a broader theory of generalized Lucas numeration systems.

No OEIS editors or other external people have been contacted from this repository.

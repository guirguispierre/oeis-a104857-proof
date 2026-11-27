#!/usr/bin/env python3
"""Exact finite audits for the A104857 greedy characterization.

The theorem itself is proved in PROOF.md.  This script independently checks the
finite base cases, tests the two lemmas exhaustively over small index ranges,
and compares the greedy characterization with exact subset-sum arithmetic.
"""

from itertools import combinations


def weights(count):
    w = [1, 3, 7]
    while len(w) < count:
        w.append(w[-1] + w[-2] + w[-3])
    return w


W = weights(40)


def greedy_high_residue(n):
    r = n
    for x in sorted((x for x in W if x >= 7 and x <= n), reverse=True):
        if r >= x:
            r -= x
    return r


def lemma3_holds_for(m):
    """Exhaustively test Lemma 3 for one parameter m."""
    assert 2 <= m <= 14
    for bits in range(1, 1 << m):
        idx = [i for i in range(m) if (bits >> i) & 1]
        total = sum(W[i] for i in idx)
        if total > W[m]:
            least = min(W[i] for i in idx)
            if total < W[m] + least:
                return False, idx, total
    return True, None, None


def lemma4_holds_for(m):
    """Exhaustively test Lemma 4 for one parameter m."""
    assert 2 <= m <= 14
    for bits in range(1, 1 << m):
        idx = [i for i in range(m) if (bits >> i) & 1]
        total = sum(W[i] for i in idx)
        if total >= W[m]:
            possible = {0}
            for i in idx:
                possible |= {s + W[i] for s in list(possible)}
            if W[m] not in possible:
                return False, idx, total
    return True, None, None


# Finite base cases used in the induction.
for m in (2, 3, 4):
    ok, idx, total = lemma3_holds_for(m)
    assert ok, (m, idx, total)
print("PASS: Lemma 3 base cases m=2,3,4 verified exhaustively")

# Additional exact audit of both lemmas, including several induction steps.
for m in range(2, 15):
    ok, idx, total = lemma3_holds_for(m)
    assert ok, ("Lemma 3", m, idx, total)
    ok, idx, total = lemma4_holds_for(m)
    assert ok, ("Lemma 4", m, idx, total)
print("PASS: Lemmas 3 and 4 verified exhaustively for m=2..14")

# Exact subset sums through one million, using a bitset.  Bit n is set exactly
# when n is a sum of distinct weights.  Each left shift is used only once.
LIMIT = 1_000_000
bits = 1
for x in W:
    if x > LIMIT:
        break
    bits |= bits << x
mask = (1 << (LIMIT + 1)) - 1
bits &= mask
bitbytes = bits.to_bytes((LIMIT + 8) // 8, "little")

def bit_is_set(n):
    return (bitbytes[n // 8] >> (n % 8)) & 1

high_weights_desc = sorted((x for x in W if x >= 7 and x <= LIMIT), reverse=True)
for n in range(LIMIT + 1):
    r = n
    for x in high_weights_desc:
        if x > n:
            continue
        if r >= x:
            r -= x
    representable = bit_is_set(n) == 1
    greedy_good = r in {0, 1, 3, 4}
    assert representable == greedy_good, (n, representable, r)
print("PASS: exact distinct-subset-sum bitset agrees with the greedy test for n=0..1000000")

# Exact audit of the dominance formula in Lemma 6 over small indices.
def max_admissible_below(values, j):
    best = 0
    for mask in range(1 << j):
        idx = [i for i in range(j) if (mask >> i) & 1]
        if any(i + 1 in idx and i + 2 in idx for i in idx):
            continue
        best = max(best, sum(values[i] for i in idx))
    return best


def place_values(seed, count):
    out = list(seed)
    while len(out) < count:
        out.append(out[-1] + out[-2] + out[-3])
    return out


T = place_values((1, 2, 4), 40)
V = place_values((7, 11, 21), 40)
for j in range(1, 13):
    assert T[j] - max_admissible_below(T, j) == 1
    expected = {0: 7, 1: 4, 2: 3}[j % 3]
    assert V[j] - max_admissible_below(V, j) == expected
print("PASS: Lemma 6 dominant-digit gaps verified exhaustively for j=1..12")


# Canonical tribonacci representation, evaluated in the high Lucas weights.
def canonical_tribonacci_indices(n):
    places = [1, 2, 4]
    while places[-1] <= n:
        places.append(places[-1] + places[-2] + places[-3])
    r = n
    out = []
    for i in range(len(places) - 1, -1, -1):
        if places[i] <= r:
            out.append(i)
            r -= places[i]
    assert r == 0
    return out


def high_evaluation(n):
    return sum(V[i] for i in canonical_tribonacci_indices(n))


# Generate h_N through one million, compare its gap type with the explicit
# tribonacci word, and check the successor increment in each suffix class.
h_values = []
n = 1
while True:
    x = high_evaluation(n)
    h_values.append(x)
    if x > LIMIT:
        break
    n += 1

word = "a"
while len(word) <= n + 1:
    word = "".join({"a": "ab", "b": "ac", "c": "a"}[c] for c in word)

for N in range(1, n):
    inds = set(canonical_tribonacci_indices(N))
    if 0 not in inds:
        category = "a"   # representation ends in 0
    elif 1 not in inds:
        category = "b"   # representation ends in 01, allowing leading zeroes
    else:
        category = "c"   # representation ends in 11
    assert category == word[N]  # position m=N+1 in the one-based word
    expected_gap = {"a": 7, "b": 4, "c": 3}[category]
    assert h_values[N] - h_values[N - 1] == expected_gap
print(f"PASS: tribonacci-word suffix/gap law verified exactly for N=1..{n - 1}")


# Generate the missing integers from the initial defect and the exact gap law,
# then compare them with the independent exact distinct-subset-sum bitset.
generated_missing = [2, 5, 6]
for x, y in zip(h_values, h_values[1:]):
    offsets = [2] if y - x in (3, 4) else [2, 5, 6]
    generated_missing.extend(x + s for s in offsets if x + s <= LIMIT)
actual_missing = [z for z in range(1, LIMIT + 1) if not bit_is_set(z)]
assert generated_missing == actual_missing
print("PASS: morphic enumeration agrees with exact subset sums through n=1000000")

# Reproduce every term displayed in the OEIS entry.
displayed = [
    2, 5, 6, 9, 13, 16, 17, 20, 23, 26, 27, 30, 34, 37, 38, 41, 44, 45,
    48, 52, 55, 56, 59, 62, 65, 66, 69, 73, 76, 77, 80, 84, 87, 88, 91,
    94, 97, 98, 101, 105, 108, 109, 112, 115, 116, 119, 123, 126, 127,
    130, 133, 136, 137, 140, 144, 147, 148, 151, 154,
]
computed = [n for n in range(1, max(displayed) + 1) if not ((bits >> n) & 1)]
assert computed == displayed, (computed, displayed)
print("PASS: all 59 displayed A104857 terms reproduced exactly")

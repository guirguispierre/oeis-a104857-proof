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

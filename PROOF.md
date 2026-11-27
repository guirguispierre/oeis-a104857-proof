# Proof of the greedy characterization for OEIS A104857

Let

\[
w_0=1,\qquad w_1=3,\qquad w_2=7,\qquad
w_i=w_{i-1}+w_{i-2}+w_{i-3}\quad(i\ge 3).
\]

Thus \(w_0,w_1,w_2,\ldots\) are the distinct positive Lucas 3-step (tribonacci-Lucas) numbers appearing in A001644, in increasing order:

\[
1,3,7,11,21,39,71,131,\ldots
\]

The defining offset of A001644 contains the initial values \(3,1,3,7,\ldots\). For subset sums only the distinct values matter. This is also the semantics of the A104857 example itself: 6 is nonrepresentable because two copies of 3 may not be used. Thus the increasing deduplicated list above is the relevant one.

Call a nonnegative integer **representable** if it is a sum of distinct terms \(w_i\). For \(n\ge0\), perform the following high-term greedy reduction:

> Whenever the current remainder is at least \(7\), subtract the largest \(w_i\) not exceeding it. Equivalently, scan the terms \(7,11,21,39,\ldots\) downward and subtract each term once when it does not exceed the current remainder.

Stop when the remainder is less than \(7\). The possible terminal residues are therefore \(0,1,2,3,4,5,6\).

**Theorem.** A nonnegative integer \(n\) is representable as a sum of distinct Lucas 3-step numbers if and only if its high-term greedy residue belongs to
\[
\{0,1,3,4\}.
\]
Consequently the positive integers in A104857 are exactly those whose greedy residue is \(2,5,\) or \(6\).

## 1. Two sum inequalities

Write
\[
S_k=\sum_{i=0}^k w_i.
\]

### Lemma 1

For every \(k\ge0\),
\[
S_k<w_{k+2}.
\]

**Proof.** We have \(S_0=1<7=w_2\) and \(S_1=4<11=w_3\). If \(S_{k-1}<w_{k+1}\), then
\[
S_k=S_{k-1}+w_k<w_{k+1}+w_k
   <w_{k+1}+w_k+w_{k-1}=w_{k+2}.
\]
The claim follows by induction. \(\square\)

### Lemma 2

For every \(k\ge0\),
\[
S_k<w_{k+1}+w_k.
\]

**Proof.** The cases \(k=0,1,2\) are immediate:
\[
S_0=1<4=w_1+w_0,\qquad S_1=4<10=w_2+w_1,\qquad S_2=11<18=w_3+w_2.
\]
For \(k\ge3\), if \(S_{k-1}<w_k+w_{k-1}\), then
\[
S_k=S_{k-1}+w_k<2w_k+w_{k-1}
   <2w_k+w_{k-1}+w_{k-2}
   =w_{k+1}+w_k,
\]
because \(w_{k+1}=w_k+w_{k-1}+w_{k-2}\). The claim follows by induction. \(\square\)

## 2. A minimum-excess lemma

For a finite nonempty set \(A\) of indices, write
\[
\sigma(A)=\sum_{i\in A}w_i,
\qquad
\mu(A)=\min_{i\in A}w_i.
\]

### Lemma 3

Let \(m\ge2\), and let \(A\subseteq\{0,1,\ldots,m-1\}\) be nonempty. If
\[
\sigma(A)>w_m,
\]
then the excess over \(w_m\) is at least the smallest selected weight:
\[
\sigma(A)\ge w_m+\mu(A).
\]

**Proof.** We induct on \(m\).

*Base cases.* For \(m=2\), all weights available to \(A\) sum to \(1+3=4<7=w_2\), so the hypothesis is vacuous. For \(m=3\), the available weights sum to \(1+3+7=11=w_3\), so again the hypothesis is vacuous. For \(m=4\), the available weights are \(1,3,7,11\), with total \(22\). The only subset whose sum exceeds \(w_4=21\) is the full set, whose sum is \(22\); its excess \(1\) equals its smallest weight \(1\).

*Induction step.* Let \(m\ge5\), and suppose the lemma is already known for \(m-3\). Since \(A\subseteq\{0,\ldots,m-1\}\), if \(m-1\notin A\), Lemma 1 gives
\[
\sigma(A)\le S_{m-2}<w_m,
\]
contrary to the hypothesis. Hence \(m-1\in A\).

Put \(B=A\setminus\{m-1\}\). Using
\[
w_m=w_{m-1}+w_{m-2}+w_{m-3},
\]
we obtain
\[
\sigma(A)-w_m
   =\sigma(B)-w_{m-2}-w_{m-3}.
\]
Thus
\[
\sigma(B)>w_{m-2}+w_{m-3}.
\]
In particular \(B\) is nonempty. Since every element of \(B\) is smaller than \(w_{m-1}\), the smallest weight in \(B\) is the same as the smallest weight in \(A\):
\[
\mu(B)=\mu(A).
\]

We distinguish three cases.

1. **\(m-2\notin B\).** Then all indices in \(B\) are at most \(m-3\), so Lemma 2 gives
   \[
   \sigma(B)\le S_{m-3}<w_{m-2}+w_{m-3},
   \]
   a contradiction. This case therefore cannot occur.

2. **\(m-2\in B\), but \(m-3\notin B\).** Put
   \[
   C=B\setminus\{m-2\}.
   \]
   Then \(C\subseteq\{0,\ldots,m-4\}\) and
   \[
   \sigma(C)=\sigma(B)-w_{m-2}>w_{m-3}.
   \]
   In particular \(C\) is nonempty, since \(w_{m-3}>0\). Thus \(C\) satisfies the hypothesis of Lemma 3 with parameter \(m-3\). By the induction hypothesis,
   \[
   \sigma(C)\ge w_{m-3}+\mu(C).
   \]
   Since removing the large index \(m-2\) does not affect the minimum,
   \(\mu(C)=\mu(B)=\mu(A)\). Consequently
   \[
   \sigma(A)-w_m=\sigma(C)-w_{m-3}\ge\mu(A).
   \]

3. **Both \(m-2\in B\) and \(m-3\in B\).** Put
   \[
   D=B\setminus\{m-2,m-3\}.
   \]
   Then
   \[
   \sigma(A)-w_m=\sigma(D).
   \]
   The left side is positive, so \(D\) is nonempty. Every index in \(D\) is at most \(m-4\), hence removing the two large indices did not affect the minimum: \(\mu(D)=\mu(B)=\mu(A)\). Therefore
   \[
   \sigma(A)-w_m=\sigma(D)\ge\mu(D)=\mu(A).
   \]

In every possible case the claimed inequality holds, completing the induction. \(\square\)

## 3. Exact extraction of the largest term

### Lemma 4

Let \(m\ge2\), and let \(A\subseteq\{0,1,\ldots,m-1\}\). If
\[
\sigma(A)\ge w_m,
\]
then some subset \(C\subseteq A\) satisfies
\[
\sigma(C)=w_m.
\]

**Proof.** Starting from \(A\), delete elements one at a time whenever the remaining sum is still at least \(w_m\). This process terminates because \(A\) is finite. Let \(C\subseteq A\) be its terminal output; equivalently, \(\sigma(C)\ge w_m\), but deleting any further element of \(C\) makes the sum smaller than \(w_m\). Write \(x=\sigma(C)\). By construction \(x\ge w_m\).

Suppose \(x>w_m\), and put \(r=x-w_m>0\). Minimality means that deleting any element of \(C\) drops the sum below \(w_m\). Thus, for every \(j\in C\),
\[
x-w_j<w_m,
\]
or equivalently
\[
r<w_j.
\]
Therefore \(r<\mu(C)\). But \(C\subseteq\{0,\ldots,m-1\}\) and \(x>w_m\), so Lemma 3 gives \(r\ge\mu(C)\), a contradiction. Hence \(x=w_m\). \(\square\)

## 4. Greedy descent preserves representability

### Lemma 5

Suppose \(n\) is representable and \(w_m\le n<w_{m+1}\) for some \(m\ge2\). Then \(n-w_m\) is representable.

**Proof.** Choose a representation of \(n\) as a sum of distinct terms. Since all terms are positive and \(n<w_{m+1}\), no term larger than \(w_m\) can occur.

If \(w_m\) itself occurs, delete it; the remaining terms represent \(n-w_m\).

Otherwise every index used in the representation is at most \(m-1\). Because the sum \(n\) is at least \(w_m\), Lemma 4 supplies a subcollection of the selected lower terms whose sum is exactly \(w_m\). Replace that subcollection by the single term \(w_m\). This is legitimate because \(w_m\) was not already used. The result is another valid distinct-term representation of \(n\), now containing \(w_m\). Delete that term to represent \(n-w_m\). \(\square\)

## 5. Proof of the theorem

### Necessity

Let \(n\) be representable. Apply the high-term greedy reduction. At each step with current value \(r\ge7\), choose \(m\ge2\) with
\[
w_m\le r<w_{m+1}.
\]
Lemma 5 shows that \(r-w_m\) is again representable. Hence representability is preserved throughout the reduction.

The terminal residue \(r\) is less than \(7\) and is still representable. No term \(7,11,21,\ldots\) can occur in such a representation, so only the distinct low terms \(1\) and \(3\) are available. Their possible distinct subset sums are
\[
0,\quad1,\quad3,\quad1+3=4.
\]
Thus the greedy residue of every representable integer lies in \(\{0,1,3,4\}\).

### Sufficiency

The high-term greedy reduction never uses the same high term twice. For the first high term \(w_2=7\), if \(7\le n<11=w_3\), the remainder is at most \(3<7\). For \(m\ge3\), if \(w_m\) is subtracted from a value \(n\) satisfying \(w_m\le n<w_{m+1}\), the new remainder satisfies
\[
n-w_m<w_{m+1}-w_m=w_{m-1}+w_{m-2}<w_m,
\]
because \(w_m=w_{m-1}+w_{m-2}+w_{m-3}\). Hence the same term cannot be selected again. The selected high terms therefore form a valid distinct-term partial representation.

If the terminal residue is \(0,1,3,\) or \(4\), it is represented respectively by
\[
\varnothing,\quad \{1\},\quad \{3\},\quad \{1,3\}.
\]
These low terms were not used in the high-term reduction, which only uses terms at least \(7\). Appending the low-term representation gives a valid distinct-term representation of the original integer.

This proves the theorem. \(\square\)

## 6. Consequence for A104857

A positive integer is missing from the distinct-subset-sum semigroup exactly when its high-term greedy residue is one of
\[
2,\quad5,\quad6.
\]
This gives a linear-time arithmetic test after the Lucas 3-step terms up to \(n\) have been generated, and in particular an exact characterization of A104857.

The OEIS comment asks for an analogue of the Wilson/Agol result for A054770. The present theorem supplies an exact algorithmic membership characterization, but it does **not** give a Beatty-type or otherwise closed \(n\)-th-term formula for A104857. It should therefore be described as a partial resolution of that request, not as a complete analogue of the Wilson/Agol formula.

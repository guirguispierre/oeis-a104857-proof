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

The OEIS comment asks for an analogue of the Wilson/Agol result for A054770. The theorem above supplies an exact algorithmic membership characterization. The next section strengthens it to an exact morphic enumeration of the sequence, though still not a one-line Beatty \(n\)-th-term formula.

## 7. Canonical high parts and their order

It is convenient to reindex the high terms as
\[
v_0=7,\qquad v_1=11,\qquad v_2=21,\qquad
v_{i+3}=v_{i+2}+v_{i+1}+v_i .
\]
Thus \(v_i=w_{i+2}\). Also define the usual positive tribonacci place values by
\[
t_0=1,\qquad t_1=2,\qquad t_2=4,\qquad
t_{i+3}=t_{i+2}+t_{i+1}+t_i .
\]
A finite binary digit vector is **admissible** when it has no three consecutive digits equal to \(1\). Carlitz, Scoville, and Hoggatt proved that every nonnegative integer has a unique representation as a sum of distinct \(t_i\) whose digit vector is admissible. Write \(\rho(N)\) for this digit vector.

### Lemma 6: dominance of the leading digit

For \(x=t\) or \(x=v\), let \(M_j(x)\) be the largest admissible sum using only indices below \(j\). Then, for every \(j\ge1\),
\[
x_j-M_j(x)=
\begin{cases}
1,&x=t,\\[2mm]
4,&x=v,\ j\equiv1\pmod3,\\
3,&x=v,\ j\equiv2\pmod3,\\
7,&x=v,\ j\equiv0\pmod3.
\end{cases}
\]

**Proof.** Partition the indices below \(j\) into disjoint consecutive triples, leaving one or two smallest indices outside the triples when \(j\not\equiv0\pmod3\). In each triple at least one index must be omitted. Since the weights increase with their indices, the largest possible sum is bounded by omitting the smallest index in each triple. That bound is attained by the following periodic patterns:

- if \(j=3q\), omit \(0,3,6,\ldots,3q-3\);
- if \(j=3q+1\), omit \(1,4,7,\ldots,3q-2\);
- if \(j=3q+2\), omit \(2,5,8,\ldots,3q-1\),

and take every remaining index below \(j\). None of these selections contains three consecutive indices, so they give \(M_j(x)\) exactly.

For \(j=1,2,3\), direct evaluation gives
\[
x_1-x_0,\qquad x_2-(x_0+x_1),\qquad x_3-(x_1+x_2),
\]
namely \(1,1,1\) for \(x=t\) and \(4,3,7\) for \(x=v\). Passing from \(j\) to \(j+3\) adds the two larger terms of the next triple to the maximum, so
\[
M_{j+3}(x)-M_j(x)=x_{j+2}+x_{j+1}.
\]
But the recurrence gives
\[
x_{j+3}-x_j=x_{j+2}+x_{j+1}.
\]
Hence \(x_j-M_j(x)\) is constant within each residue class modulo \(3\), proving the displayed formula. \(\square\)

Consequently, if two admissible digit vectors first differ at their highest differing index \(j\), the sign of their evaluation difference is determined by the digit at \(j\): the possible contribution of all lower digits is at most \(M_j(x)<x_j\). Thus the ordering of admissible digit vectors by evaluation is the same for \(t\) and for \(v\).

For \(N\ge1\), define
\[
h_N=\sum_i \rho(N)_i\,v_i,
\]
the evaluation of the ordinary tribonacci representation of \(N\) in the high Lucas weights \(v_i\). Since the \(t\)-evaluations occur in the order \(1,2,3,\ldots\), the order equivalence above implies that
\[
h_1<h_2<h_3<\cdots .
\]

These are exactly the positive high parts that can occur in the greedy reduction. Indeed, a greedy reduction cannot select three consecutive high indices \(i,i+1,i+2\): before the largest of the three was selected, the current remainder was smaller than \(v_{i+3}\), while the sum of the three is exactly \(v_{i+3}\). Conversely, if \(j\) is the highest occupied position in a canonical evaluation \(h_N\), then the whole evaluation is an admissible sum using indices at most \(j\), hence is at most \(M_{j+1}(v)<v_{j+1}\). Since it is at least \(v_j\), the first term chosen by the greedy algorithm is exactly \(v_j\); repeating the argument on the remainder shows that greedy expansion selects precisely the positions at which \(\rho(N)\) has digit \(1\). Thus \(h_1,h_2,\ldots\) is the increasing enumeration of all positive canonical high parts.

## 8. The tribonacci-word gap law

Let
\[
\mathcal T=\mathcal T_1\mathcal T_2\mathcal T_3\ldots
\]
be the tribonacci word, the fixed point of
\[
a\mapsto ab,\qquad b\mapsto ac,\qquad c\mapsto a.
\]
Duchêne and Rigo proved that, with the tribonacci representation written most-significant digit first,
\[
\mathcal T_m=
\begin{cases}
a,&\rho(m-1)\text{ ends in }0,\\
b,&\rho(m-1)\text{ ends in }01,\\
c,&\rho(m-1)\text{ ends in }11.
\end{cases}
\]
Leading zeroes may be supplied when needed for the two-digit suffixes.

### Lemma 7: successor increments

For every \(N\ge1\),
\[
h_{N+1}-h_N=
\begin{cases}
7,&\rho(N)\text{ ends in }0,\\
4,&\rho(N)\text{ ends in }01,\\
3,&\rho(N)\text{ ends in }11.
\end{cases}
\]

**Proof.** Consider the least-significant digits of \(\rho(N)\). Exactly one of the three displayed suffix types occurs: if the lowest digit is \(1\) and the next digit is also \(1\), admissibility forces the digit in position \(2\) to be \(0\).

Adding one in the \(t\)-system may be performed by the following raw adjustment, followed by carrying:

- suffix \(0\): add one unit at position \(0\);
- suffix \(01\): remove the unit at position \(0\) and add one at position \(1\);
- suffix \(11\): remove the units at positions \(0,1\) and add one at position \(2\).

In each case the raw \(t\)-evaluation increases by exactly \(1\), because \(t_0=1\), \(t_1-t_0=1\), and \(t_2-t_1-t_0=1\). Whenever three consecutive positions \(i,i+1,i+2\) are occupied, replace them by one unit at position \(i+3\). This carry preserves both the \(t\)- and \(v\)-evaluations because both sequences satisfy
\[
x_{i+3}=x_{i+2}+x_{i+1}+x_i.
\]
Choose the largest such triple at each step. Its target position \(i+3\) is unoccupied, since otherwise positions \(i+1,i+2,i+3\) would already form a larger triple. Each carry decreases the number of occupied positions by two, so the process terminates in the unique admissible representation of \(N+1\).

Therefore all carrying cancels in the \(v\)-evaluation, and the total increment is just the raw \(v\)-adjustment:
\[
v_0=7,\qquad v_1-v_0=11-7=4,\qquad
v_2-v_1-v_0=21-11-7=3.
\]
This proves the lemma. \(\square\)

Combining Lemma 7 with the Duchêne–Rigo suffix theorem gives the exact gap law
\[
h_{N+1}-h_N=
\begin{cases}
7,&\mathcal T_{N+1}=a,\\
4,&\mathcal T_{N+1}=b,\\
3,&\mathcal T_{N+1}=c.
\end{cases}
\]

## 9. Greedy high parts are lexicographically maximal

Order admissible digit vectors lexicographically from the highest index downward: at the highest index where two vectors differ, the vector with digit \(1\) there is larger.

### Lemma 8

For every nonnegative integer \(x\), the digit vector produced by the high-term greedy algorithm is the lexicographically largest admissible digit vector whose \(v\)-evaluation is at most \(x\).

**Proof.** Induct on the greedy recursion. Let \(j\) be the largest index with \(v_j\le x\); the greedy algorithm selects \(v_j\). No admissible vector with a larger leading index can have evaluation at most \(x\). A vector whose leading index is smaller than \(j\) is already lexicographically smaller than the greedy vector at position \(j\). Hence only vectors also selecting \(v_j\) need be compared.

After deleting that common leading digit, every remaining suffix has evaluation at most \(x-v_j\). By induction, the recursively produced greedy suffix is lexicographically largest among admissible suffixes within that bound. Restoring the common digit \(1\) at position \(j\) preserves the comparison. Therefore the full greedy vector is lexicographically largest. \(\square\)

In particular, suppose \(h_N\le x<h_{N+1}\). Since \(h_N\) itself is an admissible high evaluation not exceeding \(x\), Lemma 8 implies that the greedy high part of \(x\) is lexicographically at least that of \(h_N\). By the order equivalence proved after Lemma 6, its value is therefore at least \(h_N\). It is also a canonical high part and is at most \(x<h_{N+1}\). Because \(h_N\) and \(h_{N+1}\) are consecutive canonical high parts, the greedy high part must be exactly \(h_N\).

## 10. Exact morphic enumeration of A104857

The first positive high part is \(h_1=7\). Before it, the representable positive integers using only \(1,3\) are \(1,3,4\), so the initial missing integers are
\[
2,5,6.
\]

Now consider a gap \(h_{N+1}-h_N\). By Lemma 8 and the paragraph following it, every integer strictly between the two high parts has \(h_N\) as its greedy high part. If such an integer is \(h_N+s\), its terminal greedy residue is exactly \(s\), because \(0<s<h_{N+1}-h_N\le7\). The main theorem therefore gives:

- gap \(3\): only \(h_N+2\) is missing;
- gap \(4\): only \(h_N+2\) is missing;
- gap \(7\): exactly \(h_N+2,h_N+5,h_N+6\) are missing.

Equivalently, for \(m=N+1\ge2\):

\[
\boxed{
\begin{aligned}
\mathcal T_m=a&\Longrightarrow
   h_{m-1}+2,\ h_{m-1}+5,\ h_{m-1}+6\in\mathrm{A104857},\\
\mathcal T_m\in\{b,c\}&\Longrightarrow
   h_{m-1}+2\in\mathrm{A104857},
\end{aligned}}
\]
and these formulas, together with the initial terms \(2,5,6\), generate every term of A104857 exactly once in increasing order.

Here \(h_N\) is computed exactly by writing \(N\) in tribonacci representation and evaluating the same digits in the high Lucas weights \(7,11,21,\ldots\). Thus the sequence has a rigorous morphic/odometer enumeration. This is substantially stronger than the greedy membership test, but it is still not a closed Beatty-type \(n\)-th-term formula.

## 11. Exact natural density

The letter frequencies of the tribonacci word are exact. If \(\alpha\) is the tribonacci constant,
\[
\alpha^3=\alpha^2+\alpha+1,\qquad \alpha=1.839286755214161\ldots,
\]
then
\[
\operatorname{freq}(a)=\frac1\alpha,\qquad
\operatorname{freq}(b)=\frac1{\alpha^2},\qquad
\operatorname{freq}(c)=\frac1{\alpha^3}.
\]
Indeed, the incidence matrix of \(a\mapsto ab,\ b\mapsto ac,\ c\mapsto a\) is
\[
\begin{pmatrix}1&1&1\\1&0&0\\0&1&0\end{pmatrix},
\]
whose Perron root is \(\alpha\); the normalized positive Perron eigenvector is the displayed frequency vector, with normalization using \(\alpha^3=\alpha^2+\alpha+1\).

Over a long initial segment of the gap word, the expected number of missing integers contributed per gap is therefore
\[
3\operatorname{freq}(a)+\operatorname{freq}(b)+\operatorname{freq}(c),
\]
while the expected length of the corresponding integer interval is
\[
7\operatorname{freq}(a)+4\operatorname{freq}(b)+3\operatorname{freq}(c).
\]
Since the morphic enumeration accounts for every missing integer exactly, the natural density of A104857 is the ratio
\[
\boxed{
\delta(\mathrm{A104857})
=\frac{3/\alpha+1/\alpha^2+1/\alpha^3}
       {7/\alpha+4/\alpha^2+3/\alpha^3}
=\frac{3\alpha^2+\alpha+1}{7\alpha^2+4\alpha+3}}
\]
or numerically
\[
\delta(\mathrm{A104857})
=0.3815800776806074490546695619289383738944\ldots .
\]

## References

- L. Carlitz, R. Scoville, and V. E. Hoggatt, Jr., “Fibonacci representations of higher order,” *Fibonacci Quarterly* 10 (1972), 43–69.
- E. Duchêne and M. Rigo, “A morphic approach to combinatorial games: the Tribonacci case,” *RAIRO—Theoretical Informatics and Applications* 42 (2008), 375–393.

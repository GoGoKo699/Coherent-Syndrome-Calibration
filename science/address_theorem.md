# The address theorem

Let $P$ be the set of physical sites that admit trusted signed $Z$-phase biases in the [calibration model](model.md#controls-and-recorded-output). Assume the code satisfies the parity, distance and visibility hypotheses of that model.

**Theorem.** The syndrome-only calibration interface identifies $t+C_X$ if and only if $P$ contains the support of a representative of logical $Z$. The minimum number of distinct biasable sites is $d_Z$. If an adaptive protocol uses fewer than $d_Z$ distinct sites on every transcript, it leaves a remaining logical sign undetermined even when it receives the exact stabilizer sign products in advance.

## Fixed address sets

Write $\mathbb F_2^P$ for the coordinate subspace supported in $P$. The residual sign symmetry under all controls supported in $P$ is given by (2).
```math
G_P=C_Z^\perp\cap(\mathbb F_2^P)^\perp=(C_Z+\mathbb F_2^P)^\perp.
```
For a sign shift $q\in G_P$, the angle at site $j$ changes from $R_j\alpha_j+\beta_j$ to $(-1)^{q_j}(R_j\alpha_j+\beta_j)$. This follows because $q$ vanishes on $P$ and the bias vanishes outside $P$. Every sine product in [the syndrome moment identity](model.md#syndrome-moment-identity) is invariant under the shift, since it has support $z\in C_Z$ and $q\cdot z=0$. The full record law is unchanged, including under adaptive choices of controls within $P$. For each fixed record prefix the action is the same, and the next-round syndrome law agrees for that action regardless of the prepared logical state.

The bit that distinguishes the two cosets within a passive ambiguity class is $t\cdot\ell_Z$. On replacing the representative $\ell_Z$ by $\ell_Z+z$ with $z\in C_Z$, the bit changes by the already identifiable $t\cdot z$. If $\ell_Z\notin C_Z+\mathbb F_2^P$, binary duality yields $q\in G_P$ with $q\cdot\ell_Z=1$. This gives two indistinguishable sign vectors for distinct logical sign bits. Both can have the same magnitudes.

If $\ell_Z\in C_Z+\mathbb F_2^P$, then every $q\in G_P$ obeys $q\cdot\ell_Z=0$. Since $`C_X^\perp=C_Z+\mathrm{span}\{\ell_Z\}`$, this gives $G_P\subseteq C_X$. The [two-stage protocol](protocol.md) measures $t\cdot z$ for a generator basis of $C_Z$ and $t_j$ at every $j\in P$, with arbitrarily small error given enough rounds. Those data specify $t+G_P$, from which the output coset $t+C_X$ follows. In particular one may take $P$ to be the support of a minimum logical $Z$ representative. The linear-algebra equivalence shows the precise condition on any allowed set, including sets larger than $d_Z$ that contain no logical support.

## A budget on adaptive transcripts

Consider a finite calibration transcript $T$, including the identification of the control actions, the observations and any classical randomness used by the policy. Write $P(T)$ for the union of the nonzero bias addresses along that transcript. Suppose $|P(T)|\lt d_Z$ on every transcript. For each $T$, choose $q_T\in G_{P(T)}$ with $q_T\cdot\ell_Z=1$. The likelihood of that transcript for $t$ equals its likelihood for $t+q_T$ because every action along that transcript is invariant in the preceding sense. This pairs sign words with opposite bits within each given $C_Z^\perp$ coset. Conditional on such a transcript, a uniform prior on a coset still assigns probability $1/2$ to each logical bit. Thus no strategy respecting the per-transcript budget can guarantee success above $1/2$ for every sign vector. The pairing argument does not require the same adversarial shift to work for every possible path of an adaptive experiment.

## Why the missing bit can matter for recovery

After measuring syndrome $s$, choose any $Z$ correction $Z(c_s)$ with that syndrome. Let $K_s$ denote the resulting unnormalized operator on the encoded qubit. Set
```math
a(v)=i^{|v|}\prod_{j\in v}\sin\alpha_j\prod_{j\notin v}\cos\alpha_j.
```
The product expansion of $U(\alpha)$ groups the surviving error supports into two cosets:
```math
K_s=A_s I+B_s Z_L,\qquad
A_s=\sum_{v\in c_s+C_Z}a(v),\qquad
B_s=\sum_{v\in c_s+\ell_Z+C_Z}a(v).
```
The cosets have opposite weight parities, so $A_s^*B_s$ is imaginary. Therefore $K_s^\dagger K_s=p_s I$, where $p_s=|A_s|^2+|B_s|^2$. Up to an overall phase, the positive-probability normalized branch is $\exp(i\varphi_s Z_L)$.

For $q\in C_Z^\perp$, shifting the signs multiplies $A_s$ by $(-1)^{q\cdot c_s}$ and $B_s$ by $(-1)^{q\cdot c_s+q\cdot\ell_Z}$. A shift in $C_X$ supplies only a common branch phase. A shift with $q\cdot\ell_Z=1$ reverses the conditional logical rotation while preserving every $p_s$. The two logical rotations may coincide as channels at special angles. In general, their difference obstructs recovery without the missing sign.

For a fixed pair of rivals with branch angles $\pm\varphi_s$, the one-round minimax entanglement infidelity over all syndrome-dependent recovery channels is given by (3).
```math
\sum_s p_s\min\{\cos^2\varphi_s,\sin^2\varphi_s\}.
```
The average rival channel in branch $s$ applies $I$ or $Z_L$ with probabilities $\cos^2\varphi_s$ and $\sin^2\varphi_s$. For a candidate recovery channel $\mathcal R_s$, its entanglement fidelities after these two alternatives are overlaps with orthogonal Bell states in its normalized Choi state, so their sum is at most one. This upper-bounds the average fidelity by the larger probability. Applying the more likely Pauli attains the bound with the same fidelity against each rival. With fully known rotations one may invert the normalized branch and attain zero infidelity in this ideal model. This recovery statement concerns information from the calibration record. Computing the branches and realizing their exact inverses are additional costs.

## Checking the code hypotheses

There is a short visibility test. Let $S=\mathrm{supp}(z)$ for a nonzero $z\in C_Z$. There exists $h\in C_X$ with $S\subseteq\mathrm{supp}(h)$ exactly when the all-ones word of length $|S|$ is in the restriction of $C_X$ to $S$. Its dual space consists of restrictions of words in $C_X^\perp$ supported in $S$. If $|S|\lt d_Z$, every such word is a $Z$ stabilizer and has even weight. The all-ones word is orthogonal to the dual space and the required $h$ exists. A basis of the restricted space uses at most $|S|$ of the original $X$ generators, so bounded generator weights give a bounded-weight cover.

On a rotated planar patch of odd distance $d$, arrange the data at coordinates $(x,y)$ in the $d\times d$ square, with $0\leq x,y\lt d$. Use plaquette checks of type $X$ for even $x+y$ at their lower-left corner and type $Z$ for odd $x+y$. The two-site $X$ boundary checks are horizontal pairs starting at odd $x$ on $y=0$ and even $x$ on $y=d-1$. The two-site $Z$ boundary checks are vertical pairs starting at even $y$ on $x=0$ and odd $y$ on $x=d-1$. Each $Z$ check is even. Any row gives a logical $Z$ of odd weight $d$; any column is a logical $X$. The $d$ disjoint column representatives all anticommute with every logical $Z$, so $d_Z=d$. For odd $d\geq5$, the visibility test applies since the $Z$ generators have weights two and four. [Horsman et al., Sec. 7](https://arxiv.org/abs/1111.4022)

For $d=3$, label sites by $x+3y$. The following covers verify the condition directly.

| $Z$-generator support | $X$-check supports whose binary sum covers it |
| --- | --- |
| $1,2,4,5$ | $`\{4,5,7,8\},\ \{1,2\}`$ |
| $3,4,6,7$ | $`\{0,1,3,4\},\ \{6,7\}`$ |
| $0,3$ | $`\{0,1,3,4\}`$ |
| $5,8$ | $`\{4,5,7,8\}`$ |

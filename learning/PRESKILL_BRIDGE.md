# From CSS syndromes to coherent sign calibration

A CSS code can tell a controller which of its checks were violated without reading out the state of the encoded qubit. Here the controller asks a second question of those same bits. If each physical qubit picks up a small, stable rotation about its own $`Z`$ axis, which rotation signs can the controller learn, and where must it be able to apply a trusted signed phase to learn the rest?

## Read the relevant parts of Preskill

The educational anchor is **John Preskill, *Quantum Information*, Chapter 7, “Quantum Error Correction,” updated March 2026**. The [author's course index](https://preskill.caltech.edu/ph229/index.html) and [Spring 2026 course page](https://preskill.caltech.edu/ph219/ph219_2026.html) link to the [official chapter](https://www.preskill.caltech.edu/ph219/chap7_26_6A.pdf). The PDF viewer page number is the printed page number plus six.

| Chapter location | Printed pages | Foundation for this project |
|---|---|---|
| [§§7.2–7.3](https://www.preskill.caltech.edu/ph219/chap7_26_6A.pdf#page=10) | 4–10 | Distinguish information in a measurement record from the state retained by the code and any reference. |
| [§7.6](https://www.preskill.caltech.edu/ph219/chap7_26_6A.pdf#page=24) and [§§7.7–7.8](https://www.preskill.caltech.edu/ph219/chap7_26_6A.pdf#page=27) | 18–24 | Binary codes, CSS construction, check extraction, and the seven-qubit example. |
| [§§7.10.1–7.10.4](https://www.preskill.caltech.edu/ph219/chap7_26_6A.pdf#page=33), especially Eq. (7.145) | 27–34 | Stabilizer eigenspaces, binary commutation, and logical operators represented by several physical Pauli words. |
| [§7.14](https://www.preskill.caltech.edu/ph219/chap7_26_6A.pdf#page=49) | 43–44 | Restricting operators to a set of sites and locating logical operators on its complement. |
| [§§7.18.2–7.18.4](https://www.preskill.caltech.edu/ph219/chap7_26_6A.pdf#page=60) | 54–55 | Geometric intuition for CSS boundaries and logical strings. The rotated patch in this project uses its own check layout. |

The [milestone map](MILESTONES.md) uses these foundations before introducing the project's three additional steps. They are the parity calculation for coherent drift, the exact criterion for trusted bias sites, and the signed estimators for ordinary syndrome records. The [rotated-patch bridge](../science/protected_rotated_patch.md) applies the same CSS check spaces and syndrome projectors to protected logical evolution and to recovery with known rotations.

## Translate the CSS notation

The chapter's check matrices $`H_X,H_Z`$ have one generating support per row. Here $`C_X,C_Z`$ are the corresponding **row spans**, so each vector in $`C_X`$ describes a product of $`X`$ checks. Multiplying check products supported on $`h_1`$ and $`h_2`$ gives the support $`h_1+h_2`$, with cancellation on sites they share. These symbols refer to support spaces, whereas Preskill also uses $`C_X,C_Z`$ in §7.10.3 for classical codes given by matrix kernels. Orthogonality always uses the dot product over $`\mathbb F_2`$.

An $`X`$ check and a $`Z`$ word anticommute if they overlap on an odd number of sites. Thus a $`Z`$ word commutes with all $`X`$ checks exactly when its support belongs to $`C_X^\perp`$. Words in $`C_Z`$ are $`Z`$ stabilizers. In a code encoding one qubit, the other words of $`C_X^\perp`$ form one coset $`\ell+C_Z`$ of logical $`Z`$ supports. The smallest weight in that coset is $`d_Z`$.

The phase convention here uses $`\exp(i\alpha_j Z_j)`$ for a local drift. For one qubit the operator expansion has coefficients $`\cos\alpha_j`$ and $`i\sin\alpha_j`$. Conjugating a check involves the angle $`2\alpha_j`$. This distinction matters when comparing a syndrome expectation with a syndrome-conditioned state.

## Follow one syndrome in a three-qubit code

Use $`X_1X_2`$ and $`X_2X_3`$ as checks and take the simultaneous $`+1`$ space as the code. One phase error has a different two-bit syndrome on each site. A phase error on qubit 1 changes the first check only, one on qubit 2 changes both, and one on qubit 3 changes the second only. The word $`Z_1Z_2Z_3`$ changes neither check and acts as a logical Pauli on the encoded qubit.

After the product of three $`Z`$ rotations, the $`X_1X_2`$ check has expectation $`\cos(2\alpha_1)\cos(2\alpha_2)`$. The other check and their product give the corresponding two-site cosine products. The mean of each check and of their product determines the complete distribution of the two syndrome bits. Every one of those means is even in each angle.

Now keep the outcome in which both checks report $`+1`$. The no-error term and the three-error term have this same syndrome. On the encoded state their combined, unnormalized branch operator is

```math
K_{++}
= (\cos\alpha_1\cos\alpha_2\cos\alpha_3) I
- i(\sin\alpha_1\sin\alpha_2\sin\alpha_3)\bar Z.
```

Reversing any one angle reverses the direction of the conditional logical rotation. The branch probability stays the same because the coefficients of $`I`$ and $`\bar Z`$ are in phase quadrature. This is the operational distinction between the classical syndrome record and the instrument, which also includes the surviving state. In this code there are no nontrivial $`Z`$ stabilizers, so the only recovery-relevant sign combination is the product of all three signs.

## See which interference can enter a syndrome record

Consider an $`X`$-check product supported on $`h`$. Expanding the check after conjugation by the drift gives one term for each $`Z`$ support $`z`$ contained in $`h`$. Its coefficient contains sine factors on $`z`$ and cosine factors on the other sites of $`h`$.

```math
\mathbb E[Y_h]
=
\sum_{\substack{z\in C_Z\\ z\subseteq h}}
 i^{|z|}
 \prod_{j\in z}\sin(2\alpha_j)
 \prod_{j\in h\setminus z}\cos(2\alpha_j).
```

Here $`Y_h`$ is the product of the measured signs of the checks that give $`X(h)`$. To understand the restriction on the sum, first discard terms that anticommute with an $`X`$ generator because their expectation in the code is zero. A surviving support is orthogonal to every $`X`$ generator and therefore to $`h`$ itself. Since $`z`$ is contained in $`h`$, that orthogonality requires $`z`$ to have even weight. Under the project's hypothesis the $`Z`$ stabilizers are even and the entire logical $`Z`$ coset is odd. Only $`Z`$-stabilizer terms remain. Those terms are multiples of the identity on the code, which also explains why a syndrome record with this property carries no information about an arbitrary initial logical state.

A sign product associated with a $`Z`$ stabilizer can appear only if some $`X`$-check product covers its support. When the generator weight is smaller than $`d_Z`$, the existence of a cover follows by restricting the $`X`$ checks to that support and using binary orthogonality. The [address theorem](../science/address_theorem.md) gives the cover proof and also treats codes where a cover is supplied directly.

## Locate the missing sign in space

Encode the drift signs as $`(-1)^{t_j}`$. A change of sign pattern $`t\mapsto t+q`$ preserves all $`Z`$-stabilizer sign products when $`q\in C_Z^\perp`$. Changes in $`C_X`$ leave the syndrome-conditioned logical operation unchanged. A change with $`q\cdot\ell=1`$ reverses the logical sign.

Suppose trusted signed $`Z`$ biases can act only on sites $`P`$. When $`q`$ vanishes on $`P`$, using the same bias and Pauli toggles under either sign pattern makes the effective rotations differ only by reversal on $`q`$. The syndrome moments remain equal. Applying this argument conditioned on the past proves indistinguishability even when settings are chosen adaptively.

There is such a hidden logical change precisely when $`\ell`$ is outside $`C_Z+\mathbb F_2^P`$, where $`\mathbb F_2^P`$ denotes the words supported in $`P`$. If $`\ell`$ is outside that subspace, some binary linear functional vanishes on it but takes value one on $`\ell`$. Identified with a dot product by $`q`$, this functional supplies an indistinguishable sign pattern. If $`\ell`$ lies inside it, adding a $`Z`$ stabilizer moves a representative of logical $`Z`$ into $`P`$. The individual signs on that representative, combined with the measured stabilizer sign products, fix the missing sign. This is the project-specific use of the support duality that motivates Preskill's cleaning lemma.

In the three-qubit example the only representative is the full set of three sites. Probing two sites still allows the third angle to reverse the logical sign. In the rotated surface code a shortest $`Z`$ string has $`d_Z`$ sites. Any set that contains a representative suffices, so the actual layout matters in addition to the number of sites.

## Extract the signs with the usual checks

Prepare a block in the codespace. Draw independent random signs $`R_j`$ and apply $`X`$ before and after the drift on any site where $`R_j=-1`$. The resulting angle is $`R_j\alpha_j`$, using $`XZX=-Z`$. In a round without a bias, weight $`Y_h`$ by the product of the $`R_j`$ on the target stabilizer support $`z`$. Random-sign averaging keeps the $`z`$ term because the target signs then occur twice. Every competing term has at least one independent sign left over and averages to zero.

For an addressed site $`e`$, apply an additional known phase $`\exp(i B_e\delta Z_e)`$ with an independent random sign $`B_e`$. Each addressed site can receive its own sign in the same round. Weight a local check containing $`e`$ by $`R_e B_e`$. In the cosine expansion the term that survives at $`e`$ is $`-\sin(2\alpha_e)\sin(2\delta)`$. At each other site in the check the surviving cosine factors are positive when $`|\alpha_j|\lt\pi/4`$ and $`\delta=\pi/8`$. The estimator therefore gives the drift sign up to the known minus sign. Use these site signs with the measured stabilizer sign products to solve binary linear equations for the sign pattern modulo $`X`$ stabilizers.

In the three-qubit example choose $`e=1`$ and use the first check. If both sites in that check are addressed, the score mean is

```math
-\sin(2\alpha_1)\sin(2\delta)\cos(2\alpha_2)\cos(2\delta).
```

The same round yields a score for site 2 by weighting the first check with $`R_2B_2`$, and for site 3 by weighting the second check with $`R_3B_3`$. Ordinary check extraction gives all three records. The extra quantum operations are the two toggle layers and one bias layer on the addressed sites.

The smallest calibrated angle sets the minimum signal. Bounded check weights let all addressed signs be learned jointly in $`O(\theta_{\min}^{-2}\log(d_Z/\eta))`$ biased rounds for a shortest logical string and joint failure target $`\eta`$. The separately charged stabilizer-sign stage has weaker signals when its target stabilizers have higher weight. The [protocol](../science/protocol.md) specifies both budgets and the extraction model. [Extraction with faults](../science/extraction.md) shows that a fixed coherent parity error shares the same small sine factors as the desired signal. It also explains how a phase inside extraction can supply an additional reference and change the lower-bound model.

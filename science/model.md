# Model and syndrome moments

## Code and noise

Use binary vectors in $\mathbb F_2^n$ for Pauli supports. Write $X(h)=\prod_{j:h_j=1}X_j$, and write $Z(z)$ in the same way. The check spaces $C_X,C_Z$ satisfy $C_X\subseteq C_Z^\perp$, where ${}^\perp$ denotes the binary dot-product orthogonal complement. The code space is the common $+1$ eigenspace of the checks and encodes one logical qubit, so $\dim C_X+\dim C_Z=n-1$. A logical $Z$ representative $\ell_Z$ lies in $C_X^\perp\setminus C_Z$, and all representatives belong to $\ell_Z+C_Z$. Define
```math
d_Z=\min_{z\in C_Z}\lvert\mathrm{supp}(\ell_Z+z)\rvert.
```

We assume $C_Z$ consists of even-weight words, the logical $Z$ coset consists of odd-weight words, and $d_Z\geq3$. Write $z\subseteq h$ for support inclusion. An element $z\in C_Z$ is visible if $z\subseteq h$ for some $h\in C_X$. For the address theorem, the visible elements must span $C_Z$. Section [Checking the code hypotheses](address_theorem.md#checking-the-code-hypotheses) gives a sufficient test and verifies it for odd rotated surface patches.

The same product rotation acts in each calibration interval:
```math
U(\alpha)=\exp\!\left(i\sum_{j=1}^n\alpha_j Z_j\right),
\qquad
\alpha_j=(-1)^{t_j}a_j,\qquad 0\lt a_j\lt\frac{\pi}{4}.
```
The unknown binary word $t$ contains the signs. Finite-shot guarantees use $0\lt \theta_{\min}\le a_j\le\theta_{\max}\lt \pi/4$. The amplitudes are coherent, and site signs can vary independently. The magnitudes need only satisfy the bounds for active sign estimation. They are treated as known for the generic passive classification and for predicting the entire corrected instrument from a sign estimate.

## Controls and recorded output

Each shot begins in the code space. The logical state can be unknown or entangled with a reference. On a chosen subset of data qubits, apply trusted Pauli $X$ gates before the interval and the same gates after it. If $R_j=-1$ marks a toggled site, this realizes $U(R\alpha)$. Next apply a trusted signed $Z$-phase bias on sites in an allowed set $P$. For a bias vector $\beta$ supported in $P$, the effective angles are $R_j\alpha_j+\beta_j$.

Measure generators of the original stabilizer syndrome. In the ideal model the $Z$ checks are fixed, so the informative data are the $X$-check signs. Choices of toggles and biases can depend on previous syndrome data. The interface permits neither another operation within the drift layer nor additional joint measurements on the data, ancillary controls that supply another signed phase reference, or terminal logical readout. Between shots one can supply new encoded blocks or return to the code space by ideal correction. A round begins in the code space even if its logical state depends on previous records.

The output is a representative of $t+C_X$. Shifts by $C_X$ change the branch amplitudes by unobservable phases, as shown in the [address theorem](address_theorem.md#why-the-missing-bit-can-matter-for-recovery). The address budget counts distinct sites on which the trusted signed phase may be applied. Gate counts, the number of such pulses and the number of syndrome rounds are separate resources.

## Syndrome moment identity

Let $`Y_h\in\{+1,-1\}`$ be the product of the measured signs of the independent $X$ generators whose binary sum is $h$. Its expectation equals the expectation of $U^\dagger X(h)U$ on the input code state. For any real effective angle vector $\gamma$,
```math
U(\gamma)^\dagger X(h)U(\gamma)
=
X(h)\prod_{j\in h}\bigl[\cos(2\gamma_j)I+i\sin(2\gamma_j)Z_j\bigr].
```
After restricting to the code space, only terms $z\in C_X^\perp$ survive. Each remaining support is contained in $h$, so its weight is even by $h\cdot z=0$. It therefore belongs to $C_Z$, and $X(h)Z(z)$ acts as the identity on the code space. This gives the syndrome moment identity (1).
```math
M_h(\gamma)=\mathbb E_\gamma Y_h
=
\sum_{\substack{z\in C_Z\\z\subseteq h}}
(-1)^{|z|/2}
\prod_{j\in z}\sin(2\gamma_j)
\prod_{j\in h\setminus z}\cos(2\gamma_j).
```
All these restricted operators are scalar. Thus the full syndrome law is independent of the encoded input, even with a reference. Indeed the $Y_h$ form the character basis of the syndrome distribution. If $X(h)=\prod_i X(h_i)^{u_i}$ and the $i$-th check reports $(-1)^{s_i}$, then $Y_h=(-1)^{u\cdot s}$. Fourier inversion determines the probability of every $s$ from the moments.

## Passive sign identifiability

Let $V$ be the span of the visible $Z$ stabilizers. With $\beta=0$ and no toggling, shifts of $t$ in $V^\perp$ preserve the full syndrome law at any magnitudes. Conversely, suppose two sign words disagree on $V$, so they disagree on at least one visible $z$. For a cover $h$ of $z$, divide $M_h$ by the positive $\prod_{j\in h}\cos(2a_j)$. Equation (1) becomes a polynomial in the variables $\tan(2a_j)$ with one distinct square-free monomial for each included support. The coefficient for $z$ changes sign between the two words. Their moment difference is therefore a nonzero polynomial.

There are finitely many sign pairs. Outside the union of their polynomial zero sets, the passive law identifies exactly $t+V^\perp$. The statement is generic in the joint vector of magnitudes and does not guarantee visibility at each particular profile. The controlled estimator in the [protocol](protocol.md#stage-1-learn-the-stabilizer-sign-products) resolves the visible products at every profile within the stated positive angle bounds.

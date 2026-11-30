# Extraction faults and calibration

The [address theorem](address_theorem.md) uses ideal syndrome extraction. Two extensions distinguish when the calibration scores retain their signs and when the address converse survives. Both start from a fresh encoded block in each calibration round. In this account all Pauli toggles and phase pulses are trusted.

## Pauli faults in Clifford extraction

Use a fixed nonadaptive Clifford circuit with final Pauli readout for the syndrome extraction. For any specified Pauli-fault history within that circuit, propagate the Paulis through the remaining Clifford gates. The resulting output Pauli flips a deterministic set of measured bits. Thus the classical record has the ideal distribution with a mask added to its syndrome bits. This statement concerns the measured classical record; faults may also corrupt the retained data.

If the distribution of the fault mask is independent of the drift signs, both gauge-related hypotheses still give the same records. This preserves the address converse even if faults are correlated across locations. The same argument works conditionally on the chosen controls and the past transcript if the conditional mask law is common to both hypotheses.

For a fixed character of the syndrome, call its ideal measured parity $Y_h$. Let $a_h$ be the mean sign by which the fault mask multiplies that parity. If the mask distribution is also independent of the fresh random calibration signs, both calibration scores for $h$ are attenuated by $a_h$. For independent fault locations,

```math
a_h=\prod_{\ell}(1-2p_\ell(h)),
```

where $p_\ell(h)$ is the probability that a fault at location $\ell$ propagates to a Pauli that flips the chosen parity. If at most $L$ locations can flip it and each $p_\ell(h)$ is bounded by $p\lt 1/2$, the observed score has the right sign and needs at most a factor $(1-2p)^{-2L}$ in the sample upper bound. Bounded-depth, bounded-degree extraction and bounded-weight relevant checks give a bounded backward cone. Independent classical readout flips are the special case with one location per syndrome bit. A correlated mask can preserve the converse while erasing the signal, for example by randomizing the parity.

## Fixed coherent extraction errors

Let $A_h$ be the Heisenberg observable for the measured parity with the actual extraction operation. Equivalently, it is the difference between the two parity outcome effects on the data just after the calibration controls. Assume extraction is independent of the fresh toggle and bias bits and that

```math
\lVert A_h-X(h)\rVert_\infty\leq\epsilon_h.
```

A weighted average over one random drift sign is the Heisenberg map

```math
\mathcal D_\alpha(O)
=\frac{e^{-i\alpha Z}Oe^{i\alpha Z}-e^{i\alpha Z}Oe^{-i\alpha Z}}{2}
=i\sin(2\alpha)O_- Z,
\qquad O_-=\frac{O-ZOZ}{2}.
```

Its induced operator norm is at most $\lvert\sin(2\alpha)\rvert$. An unweighted average of either sign is a contraction. The overall score is an expectation of the resulting operator in the encoded state. In the first stage, the perturbation of the mean for $z\subseteq h$ is therefore bounded by

```math
\epsilon_h\prod_{j\in z}\lvert\sin(2\alpha_j)\rvert.
```

This is the full sine factor in the ideal signal. The sign is correct whenever $\epsilon_h$ lies below the remaining cosine factor $\prod_{j\in h\setminus z}\cos(2\alpha_j)$.

In the bias stage, the two independent weight factors at site $e$ compose $\mathcal D_{\alpha_e}$ and $\mathcal D_\delta$. The resulting score perturbation is at most $\epsilon_h\lvert\sin(2\alpha_e)\sin(2\delta)\rvert$. The ideal cosine factor is

```math
C_{h,e,P}=\prod_{j\in h\setminus\{e\}}\cos(2\alpha_j)
\prod_{j\in(h\cap P)\setminus\{e\}}\cos(2\delta).
```

A uniform positive difference between this factor and $\epsilon_h$ keeps the same power of the weak rotation magnitude in the round bound, with the constant set by the square of the inverse margin. A circuit-level sufficient bound on $\epsilon_h$ is the sum of diamond-norm channel errors over the parity's backward cone, by replacing the local gates one at a time. This uses the same supports for the ideal and faulty gates.

## When the converse changes

Even a small fixed signed phase inside the extraction circuit can supply a reference the ideal interface lacks. For example, take the three-qubit phase-flip repetition code with $X$ checks on qubits $1,2$ and $2,3$, and insert an additional post-drift phase $e^{i\beta_j Z_j}$ at every site before ideal extraction. There are no nonidentity $Z$ stabilizers. With no deliberate bias pulse and a check $h$ containing $e$, the toggle-weighted parity has mean

```math
-\sin(2\alpha_e)\sin(2\beta_e)
\!\!\prod_{j\in h\setminus\{e\}}\!\!\cos(2\alpha_j)\cos(2\beta_j).
```

Known, nonzero $\beta_e$ in the small-angle regime reveal each sign, despite the absence of deliberately supplied bias sites. This counterexample explains why the exact address lower bound transfers to sign-independent syndrome masks but does not transfer device by device to arbitrary coherent extraction. In a minimax noise class that includes ideal extraction, the ideal instance still gives the same lower bound. Conversely, faults that depend on the current mask bits can introduce a false offset into a weighted score, so the constant coherent-error tolerance above requires fixed, setting-independent extraction.

# Coherent Syndrome Calibration

**Which signs of coherent physical errors can an error-correction syndrome reveal?** On a one-qubit odd-parity CSS code, the syndrome can reveal products of rotation signs on $Z$ stabilizers. One remaining sign changes the conditional logical rotation. To recover it using only syndromes and trusted signed $Z$ pulses, the pulse sites must contain the support of a logical $Z$ operator.

For an odd-distance rotated planar surface-code patch of distance $d$, exactly $d$ such sites suffice out of $d^2$ data qubits. A shortest logical $Z$ string gives a choice of sites. Any set that contains no logical $Z$ support leaves two physical rotation patterns with identical syndrome records and opposite coherent logical corrections.

| Setting | Result |
|---|---|
| Passive syndrome record | At generic fixed magnitudes, the record identifies exactly the sign products of the $Z$ stabilizers contained in products of $X$ checks. |
| Trusted Pauli toggles | A weighted syndrome average extracts those sign products at every nonzero angle in the stated range. |
| Trusted signed $Z$ pulses | A second weighted average resolves all physical signs on a logical $Z$ string in parallel. The stabilizer sign products and the signs along that string determine the rotation pattern up to $X$-stabilizer conjugation. |

## Sister projects

| Project | Question on the same rotated surface-code patch |
|---|---|
| [Error-Transparent Locality](https://github.com/GoGoKo699/Error-Transparent-Locality) | What interaction order and native coupling budget does a logical Hamiltonian require to keep its rate through Pauli faults? |
| [Syndrome Reversibility Distance](https://github.com/GoGoKo699/Syndrome-Reversibility-Distance) | When can recovery invert a known product unitary after measuring the original syndrome? |
| **Coherent Syndrome Calibration** | Which sites need trusted phase biases to learn the signs of an unknown static product rotation? |

The [rotated-patch bridge](science/protected_rotated_patch.md) connects the three results on the unchanged encoding. It also shows that a commuting protected drive can run during calibration without changing any ideal syndrome probabilities.

## Circuit and guarantees

Use fresh encoded blocks. In each round, draw one random bit per site and apply the corresponding physical $X$ gates before and after the drift interval. In the second calibration stage, apply independently signed phase pulses on the chosen logical string before measuring the ordinary CSS syndrome. Assign a sign to each recorded parity using the same random bits. Average the scores and solve binary linear equations for a representative rotation-sign pattern. No logical measurement enters the protocol.

For bounded check weights and angles bounded away from $\pi/4$, let $\theta_{\min}$ be the smallest rotation magnitude, $w_Z$ the largest $Z$-generator weight, and $\eta$ the allowed failure probability. All stabilizer signs can be estimated in $O(\theta_{\min}^{-2w_Z}\log(n/\eta))$ rounds. The additional bias stage takes $O(\theta_{\min}^{-2}\log(d_Z/\eta))$ rounds and applies $d_Z$ phase pulses per round, where $d_Z$ is the shortest logical $Z$ weight. Each round also uses Pauli toggles and ordinary check-extraction gates on the block.

The lower bound concerns the stated syndrome-only calibration interface for one static commuting drift layer. Fixed stochastic Pauli faults in Clifford extraction act as syndrome-bit flips. Fixed extraction errors with sufficiently small parity-observable error also preserve the estimator's signs, with a cost set by the resulting signal margin. Coherent extraction can itself provide a phase reference, which changes the conditions for the address lower bound.

## Read the science

| Question | Account |
|---|---|
| Which code and drift assumptions determine the syndrome law? | [Model](science/model.md) |
| Why does the accessible set need to contain a logical operator? | [Address theorem](science/address_theorem.md) |
| How do the gates, scores and round counts fit together? | [Calibration protocol](science/protocol.md) |
| How do calibration and protected logical control share the same patch? | [Rotated-patch bridge](science/protected_rotated_patch.md) |
| How does this compare with prior coherent-error calibration? | [Related work](references/RELATED_WORK.md) and [bibliography](references/references.bib) |
| How can I check the formulas on a finite code? | [Verification](verification/README.md) |

## Learn and reproduce

The [Preskill bridge](learning/PRESKILL_BRIDGE.md) connects Chapter 7 of *Quantum Information* to the binary check spaces, syndrome measurements, and logical operators used here. The [30 milestones](learning/MILESTONES.md) lead from the basic code model to the address lower bound and the matching circuit. The [reader guide](llms.txt) maps specific questions to the proof and learning routes.

Run the finite checks with Python 3 from the repository root:

    python3 code/verify_calibration.py

The verifier compares the syndrome law and calibration scores with direct coherent amplitude sums for phase-flip repetition, Steane, and distance-three rotated planar codes. The general result follows from the proof.

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).

# Scientific account

Coherent single-qubit rotations can leave a logical phase that depends on the syndrome. Here the extraction circuit is also the calibration instrument. The problem is to determine which products of the physical rotation signs the record reveals, and where trusted phase controls have to act to resolve the remaining logical sign.

The main result applies to one-logical-qubit CSS codes with even $Z$ stabilizers, an odd logical $Z$ coset, and visible $Z$-stabilizer generators. A set of controllable sites suffices exactly when it contains a representative of logical $Z$. A two-stage circuit attains this limit using ordinary syndrome bits and estimates all the signs on the chosen logical string in parallel.

| Question | Account |
| --- | --- |
| Which noise, controls and data does calibration use? | [Model and syndrome moments](model.md) |
| Why does the support of logical $Z$ decide accessible calibration? | [Address theorem and proof](address_theorem.md) |
| How do I choose checks, run a shot and recover the signs? | [Circuit, sample bounds and extraction noise](protocol.md) |
| How do extraction faults change the scores and the lower bound? | [Extraction robustness](extraction.md) |
| How does a known protected drive affect the calibration record on the same patch? | [Rotated-patch bridge](protected_rotated_patch.md) |
| What does the result add to earlier coherent calibration? | [Related work](../references/RELATED_WORK.md) |

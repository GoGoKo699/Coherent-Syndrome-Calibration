# Reproduce the small-code checks

From the repository root, run the verifier with Python 3.10 or later. It uses the standard library.

```sh
python3 code/verify_calibration.py
```

The verifier expands the product of physical $Z$ rotations into Pauli-word amplitudes. It sums these amplitudes within each syndrome and logical coset to obtain the two coefficients of each corrected branch. It compares the resulting probabilities with the closed-form syndrome parities for every sign assignment at a fixed inhomogeneous angle profile. It also checks the residual sign symmetry of the branch coefficients and enumerates every candidate set of pulse sites.

The circuit check averages directly over all Pauli $X$ toggles and all independent signed biases along one minimum logical $Z$ support per code. It compares the Walsh and signed-bias scores with their formulas after adding independent classical check-report flips of differing rates.

A separate check on phase-flip repetition adds a fixed, known coherent $Z$ offset on each data qubit after the toggled drift and before the syndrome measurement. The resulting parity scores recover every drift sign with zero deliberate bias pulses. In this modified interface the extraction already supplies signed phase references, so the ideal-extraction lower bound does not apply.

| Code | Sign assignments | Syndromes | Passive classes at the tested magnitudes | Minimum pulse-site sets |
|---|---:|---:|---:|---:|
| Phase-flip repetition | 8 | 4 | 1 | 1 |
| Steane | 128 | 8 | 8 | 7 |
| Rotated surface, distance three | 512 | 16 | 16 | 8 |

These are finite floating-point checks of the stated model. Exponential enumeration makes them suitable for small codes. The general statements follow from the analytic proofs in [science](../science/).

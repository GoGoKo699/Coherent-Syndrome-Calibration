# Verification

Run the finite verifier from the repository root with Python 3.10 or newer. It uses only the standard library.

    python3 code/verify_calibration.py

The code builds the $Z$-error amplitudes of a product rotation, sums the amplitudes within each syndrome and logical coset, and computes the resulting probabilities. It checks three small codes at an inhomogeneous angle profile. For each code it examines all physical sign assignments, checks the stabilizer sign equivalence classes and tests whether an address subset contains a logical $Z$ support. It also checks the parity formulas and the randomized calibration scores against direct enumeration, including independent classical readout flips. A final check recovers all three signs in the repetition code using only a fixed phase inside extraction and no deliberate bias.

| Code | Sign assignments | Syndromes | Passive sign classes | Minimum three-site address sets |
|---|---:|---:|---:|---:|
| Phase-flip repetition | 8 | 4 | 1 | 1 |
| Steane | 128 | 8 | 8 | 7 |
| Rotated planar, distance three | 512 | 16 | 16 | 8 |

The verifier exercises the formulas at finite examples. Read the [address theorem](../science/address_theorem.md) for the general lower bound and the [protocol](../science/protocol.md) for the sample-complexity and extraction conditions.

# Calibration alongside a protected logical gate

The same odd-distance rotated planar surface-code patch supports three capabilities. Each uses the original stabilizer checks and the geometry in the [address theorem](address_theorem.md#checking-the-code-hypotheses).

| Capability | Result on the unchanged patch |
|---|---|
| Calibrate a static field of unknown local $Z$-rotation signs | Exactly $d$ sites with trusted signed phase biases suffice. An address set works precisely when it contains support for a logical $Z$. |
| Recover an encoded state after a known product unitary and full ideal syndrome extraction | Even stabilizer weight and odd logical weight give syndrome reversibility distance $r_S=\infty$. Each nonzero-probability branch can be inverted with knowledge of the unitary. |
| Keep the logical $Z$ rate through all Pauli errors of weight at most two | At odd distance $d\geq5$, the native Pauli order is at least $d+6$. The order and normalized coupling budget at the minimum are $(11,425/26)$ for $d=5$ and $(13,25)$ for $d=7$. |

The gate proof and certificates are in [Error-Transparent Locality](https://github.com/GoGoKo699/Error-Transparent-Locality/blob/47724c016826b9c49a1e37b65c802e429860a69a/science/rotated_surface_patch.md). The general support classification is in [Syndrome Reversibility Distance](https://github.com/GoGoKo699/Syndrome-Reversibility-Distance/blob/f5ad3a00d37a87affbc6d738b62a6f92ebb6d8b8/science/support_criterion.md). The corresponding branch-unitarity theorem for this code family is established by [Cheng et al., Theorem 2](https://arxiv.org/html/2412.04414v2). The calibration address theorem assigns a spatial requirement to learning the unknown signs. Gate order is the maximum number of qubits in a native Pauli term. The normalized coupling budget is $J/\omega$, where $J$ sums the absolute native Pauli coefficients and $\omega$ is half the target logical spectral width.

## A commuting drive leaves the calibration record unchanged

Consider the [ideal calibration interface](model.md#controls-and-recorded-output), with one addition. During the static $Z$ drift interval, a specified pure-$Z$ Hamiltonian runs simultaneously. Each of its Pauli terms individually commutes with all the original checks. The protected logical $Z$ gates in the sister construction have this property. The sign protocol still uses the same initial encoded blocks, Pauli toggles before and after the joint interval, and phase biases after the second toggle layer. Take the extraction to be ideal and assume no other faults during these calibration rounds.

Let $W$ be the drive propagator over the interval, $T_R$ the product of the selected $X$ toggles, and $\Pi_s$ the original syndrome projector. The drive commutes with the $Z$ drift and the $Z$ biases. Conjugating by $T_R$ only changes signs of the drive's Pauli coefficients, so $W_R=T_R W T_R$ still commutes with every $\Pi_s$. In the notation of the [model](model.md), the unitary immediately before extraction is $W_R U(\gamma)$ with $\gamma_j=R_j\alpha_j+\beta_j$. For an initial state $\rho$ in the code space,

```math
\begin{aligned}
p_s^{\mathrm{drive}}
 &=\mathrm{Tr}\!\left[\Pi_s W_R U(\gamma)\rho U(\gamma)^\dagger W_R^\dagger\right]\\
 &=\mathrm{Tr}\!\left[\Pi_s U(\gamma)\rho U(\gamma)^\dagger\right]
 =p_s.
\end{aligned}
```

This holds for every toggle and bias choice, including choices based on earlier records. The address lower bound and the two-stage estimator therefore carry over with the same phase-bias sites and sample counts. The equality concerns the classical record. The conditional quantum state still acquires the restriction of $W_R$ to its syndrome sector.

For a subsequent run without the calibration toggles and biases, any representative of the calibrated sign coset suffices to compute the combined conditional operation when the drift magnitudes and drive are known. Changing the representative conjugates the drift by an $X$ stabilizer. That stabilizer acts trivially on the input code, commutes with the drive, and acts by a scalar sign in each measured sector. Thus the ambiguity contributes only a branch phase and does not change the recovery channel required to undo the drift relative to the intended gate.

The gate's two-fault guarantee concerns discrete Pauli faults during protected evolution. An $X$ or $Y$ jump during simultaneous coherent drift can flip the drift phase accumulated after that jump. The unchanged-record argument assumes the stated static drift throughout each shot, and the same-patch results place no fault threshold or recovery cost on the combined imperfect experiment.

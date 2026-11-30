# Coherent syndrome calibration in 30 milestones

The first 12 milestones develop the model from Pauli supports and check extraction to the complete calibration question. The next 18 have more room because they link the syndrome formula to the converse for a layout of trusted phases and to the circuit that attains it. The [Preskill bridge](PRESKILL_BRIDGE.md) connects both phases to the relevant parts of Chapter 7 and works through a three-qubit example.

| Milestones | What they establish |
|---|---|
| [M01](#m01-the-encoded-qubit)–[M05](#m05-logical-z-representatives-and-distance) | Encoded states, check spaces and logical supports |
| [M06](#m06-a-coherent-local-rotation)–[M12](#m12-the-complete-calibration-question) | The coherent drift, complete syndrome record and calibration task |
| [M13](#m13-conjugate-one-x-check)–[M18](#m18-read-the-logical-action-behind-the-same-record) | Visible stabilizer signs and the hidden logical action |
| [M19](#m19-a-bias-cannot-touch-a-change-outside-its-support)–[M25](#m25-exact-address-count-and-layout) | The support converse and matching bias construction |
| [M26](#m26-rotate-the-patch-into-a-concrete-experiment)–[M30](#m30-the-complete-scientific-account) | Rotated-code implementation, resource counts, evidence and scope |

## Phase I — background and preliminaries

### M01 The encoded qubit

**Central question.** What survives when several physical qubits are restricted to a code space?

**Understanding target.** Distinguish the physical register, the two-dimensional codespace and a possible reference that shares entanglement with the encoded qubit.

**Dependencies and role.** Entry point. Identifies the system placed in each calibration round.

**Conceptual connection.** The syndrome can be analyzed as an observable on the codespace while the reference remains untouched.

**Read.** [Preskill §§7.2–7.3](https://www.preskill.caltech.edu/ph219/chap7_26_6A.pdf#page=10), [Model](../science/model.md).

### M02 Pauli support and binary parity

**Central question.** How does an overlap of sites decide which checks see a phase error?

**Understanding target.** Read a binary word as a Pauli support, compute its weight and use the binary dot product to obtain the commutation sign of an X word with a Z word.

**Dependencies and role.** M01. Replaces operator-by-operator commutation with a local calculation on supports.

**Conceptual connection.** Overlaps at an odd number of sites flip a measured check. Products of checks add their supports modulo two.

**Read.** [Preskill §§7.6–7.8](https://www.preskill.caltech.edu/ph219/chap7_26_6A.pdf#page=24), [Preskill §§7.10.1–7.10.4](https://www.preskill.caltech.edu/ph219/chap7_26_6A.pdf#page=33), [Notation bridge](PRESKILL_BRIDGE.md#translate-the-css-notation).

### M03 CSS checks and the code space

**Central question.** Why can all the listed X and Z checks be measured together?

**Understanding target.** Identify a row span of X or Z check supports, verify orthogonality of the two spans and recognize the code as the common positive eigenspace.

**Dependencies and role.** M01–M02. Organizes individual commuting observables into one code.

**Conceptual connection.** The experiment takes these checks as fixed. Every parity of the X-check record is a support word in the X-check span.

**Read.** [Preskill §§7.6–7.8](https://www.preskill.caltech.edu/ph219/chap7_26_6A.pdf#page=24), [Preskill §§7.10.1–7.10.4](https://www.preskill.caltech.edu/ph219/chap7_26_6A.pdf#page=33), [Model](../science/model.md).

### M04 Binary orthogonality and restrictions

**Central question.** What is lost or retained when a binary vector is restricted to some sites?

**Understanding target.** Distinguish the restriction of a vector to a set from a full vector supported in that set. Describe how a restricted span and an orthogonal constraint interact.

**Dependencies and role.** M02–M03. Adds the finite linear algebra used to choose supports.

**Conceptual connection.** A parity assignment on a probe set can be analyzed by extending it by zero and testing full-space orthogonality.

**Read.** [Preskill §§7.6–7.8](https://www.preskill.caltech.edu/ph219/chap7_26_6A.pdf#page=24), [Preskill §7.14](https://www.preskill.caltech.edu/ph219/chap7_26_6A.pdf#page=49), [Notation bridge](PRESKILL_BRIDGE.md#translate-the-css-notation), [Address theorem](../science/address_theorem.md).

### M05 Logical Z representatives and distance

**Central question.** How can two physical words realize the same logical Z?

**Understanding target.** Identify the Z-check span inside the orthogonal complement of the X-check span. Explain why adding any Z check changes the support of a logical representative while preserving its encoded action.

**Dependencies and role.** M03–M04. Moves from a physical word to its equivalence class.

**Conceptual connection.** The minimum support of the class defines the Z distance and supplies a concrete candidate probe set.

**Read.** [Preskill §§7.10.1–7.10.4](https://www.preskill.caltech.edu/ph219/chap7_26_6A.pdf#page=33), [Notation bridge](PRESKILL_BRIDGE.md#translate-the-css-notation), [Model](../science/model.md).

### M06 A coherent local rotation

**Central question.** What is the difference between a signed phase and a random Z error?

**Understanding target.** Expand a local Z rotation into an identity term and a Z term with a relative imaginary amplitude. Track the sign of the sine coefficient.

**Dependencies and role.** M01–M02. Describes the physical disturbance before measurement.

**Conceptual connection.** Changing the sign keeps each single-qubit Pauli probability the same but changes the coherent amplitude used in products.

**Read.** [Preskill §§7.2–7.3](https://www.preskill.caltech.edu/ph219/chap7_26_6A.pdf#page=10), [Model](../science/model.md), [Notation bridge](PRESKILL_BRIDGE.md#translate-the-css-notation).

### M07 The syndrome as a measurement record

**Central question.** What information does a round of CSS extraction return?

**Understanding target.** Explain how ancillas report the eigenvalues of commuting generators. Track which report bits can change under a Z word and how a product of report signs gives a higher parity moment.

**Dependencies and role.** M02–M03 and M06. Attaches the physical drift to a fixed measurement.

**Conceptual connection.** The controller receives classical bits associated with X checks rather than data-qubit measurement outcomes.

**Read.** [Preskill §§7.6–7.8](https://www.preskill.caltech.edu/ph219/chap7_26_6A.pdf#page=24), [Model](../science/model.md), [Calibration protocol](../science/protocol.md).

### M08 A recorded branch and the surviving state

**Central question.** How can a syndrome distribution conceal different conditional quantum operations?

**Understanding target.** Separate a branch probability from the operation on the state given that branch. In the three-qubit code, identify the distinct physical terms that both give the trivial syndrome.

**Dependencies and role.** M01, M05–M07. Joins logical action, coherent amplitudes and measurement.

**Conceptual connection.** The same bit probabilities can accompany opposite coherent logical rotations, including on a state entangled with a reference.

**Read.** [Preskill §§7.2–7.3](https://www.preskill.caltech.edu/ph219/chap7_26_6A.pdf#page=10), [Three-qubit example](PRESKILL_BRIDGE.md#follow-one-syndrome-in-a-three-qubit-code), [Model](../science/model.md).

### M09 Completeness of syndrome parities

**Central question.** Why do parity means describe the whole ideal classical record?

**Understanding target.** Use the product of sign indicators to recover the probability of a particular outcome string from all parity means, including the constant mean.

**Dependencies and role.** M03 and M07. Connects the individual check products to the complete record.

**Conceptual connection.** Equality of all syndrome moments rules out distinguishing two models by any statistic of that record.

**Read.** [Interference calculation](PRESKILL_BRIDGE.md#see-which-interference-can-enter-a-syndrome-record), [Model](../science/model.md).

### M10 Local phase controls and addressed sites

**Central question.** Which operations does calibration actually get to change?

**Understanding target.** Specify a stable product layer, the trusted X operations enclosing that layer and the signed phase biases available on a chosen set of sites.

**Dependencies and role.** M06–M07. Distinguishes programmable changes to a round from its fixed extraction step.

**Conceptual connection.** Calibrating with a signed phase at a site fixes its physical phase reference. A blind X toggle simply reverses the local angle.

**Read.** [Model](../science/model.md), [Gate sequence and scores](PRESKILL_BRIDGE.md#extract-the-signs-with-the-usual-checks), [Calibration protocol](../science/protocol.md).

### M11 Estimating signs from shots

**Central question.** How does a nonzero mean give a reliable sign estimate?

**Understanding target.** Relate a bounded signed score to its mean and use its minimum magnitude to explain the inverse-square repetition cost at a given failure probability.

**Dependencies and role.** M07 and M09–M10. Turns accessible moments into a statistical task.

**Conceptual connection.** Parallel acquisition reuses a record to estimate several scores. Simultaneous confidence still accounts for every requested sign.

**Read.** [Calibration protocol](../science/protocol.md).

### M12 The complete calibration question

**Central question.** Which unknown object must the experiment recover?

**Understanding target.** State the model, permitted controls, classical observation and desired sign quotient. Separate the number of biasable sites from shot count, gate count and physical angle precision.

**Dependencies and role.** M01–M11. Integrates the physical and algebraic model before the theorem.

**Conceptual connection.** The output is sufficient to describe the ideal conditional instrument when the magnitudes are given. The classical record and the encoded payload have different roles.

**Read.** [Model](../science/model.md), [Address theorem](../science/address_theorem.md), [Calibration protocol](../science/protocol.md).

## Phase II — scientific contribution

### M13 Conjugate one X check

**Central question.** Why does the check see twice the drift angle?

**Understanding target.** Expand the conjugated X check into a product of cosine terms and Z terms with sine factors. Identify one coefficient for each subset of the check support.

**Dependencies and role.** M02, M06 and M12. Begins the new argument with a single measured observable.

**Conceptual connection.** The doubled angles control the measured sign signal, while the original angles control the unmeasured Pauli expansion of the state.

**Read.** [Interference calculation](PRESKILL_BRIDGE.md#see-which-interference-can-enter-a-syndrome-record), [Model](../science/model.md).

### M14 Odd logical words disappear from the moments

**Central question.** Why can a logical Z word survive a zero syndrome and still be absent from every syndrome parity mean?

**Understanding target.** Explain why a subset of the measured check support can survive only with even weight, and use the parity assumptions to exclude the odd logical Z coset.

**Dependencies and role.** M05, M08–M09 and M13. Filters the local expansion by commutation and parity.

**Conceptual connection.** Every surviving Z term is a stabilizer. The resulting moment operators are scalar on the code, independently of its input state.

**Read.** [Interference calculation](PRESKILL_BRIDGE.md#see-which-interference-can-enter-a-syndrome-record), [Model](../science/model.md), [Address theorem](../science/address_theorem.md).

### M15 Cover a stabilizer with an X-check product

**Central question.** Which Z-stabilizer sign products can appear in prior moments?

**Understanding target.** Explain the containment requirement for a visible Z support and use the restriction test to see why a generator lighter than the Z distance always has a cover.

**Dependencies and role.** M04–M05 and M13–M14. Identifies the project-specific condition giving all stabilizer signs.

**Conceptual connection.** The argument can find the covering support from a small set of X generators that intersect the target, which keeps weights bounded on sparse layouts.

**Read.** [Interference calculation](PRESKILL_BRIDGE.md#see-which-interference-can-enter-a-syndrome-record), [Address theorem](../science/address_theorem.md).

### M16 Use X toggles to separate stabilizer terms

**Central question.** How can the controller isolate one term when many enter the same check parity?

**Understanding target.** Compute the expectation after weighting by the product of independent toggle signs on the target support. Explain why only the matching support survives.

**Dependencies and role.** M10 and M13–M15. Gives an unbiased estimator of a specified coefficient.

**Conceptual connection.** For a visible stabilizer this coefficient has a known parity factor and a sign that is the product of the physical drift signs on that stabilizer.

**Read.** [Gate sequence and scores](PRESKILL_BRIDGE.md#extract-the-signs-with-the-usual-checks), [Calibration protocol](../science/protocol.md).

### M17 Learn the observable sign quotient

**Central question.** Which sign patterns still agree after every stabilizer sign has been measured?

**Understanding target.** Represent a sign flip by a binary word and show that preserving every Z-check sign product is exactly orthogonality to the Z-check span.

**Dependencies and role.** M03 and M14–M16. Combines the local estimators into a global indistinguishability class.

**Conceptual connection.** The no-bias ambiguity leaves action equivalent up to one logical sign after quotienting by the X checks.

**Read.** [Address theorem](../science/address_theorem.md), [Calibration protocol](../science/protocol.md), [Support argument](PRESKILL_BRIDGE.md#locate-the-missing-sign-in-space).

### M18 Read the logical action behind the same record

**Central question.** Which of the remaining changes can affect recovery?

**Understanding target.** Split a syndrome branch into two Z cosets, distinguish their weight parity and explain why only the relative sign between their amplitudes can rotate the encoded state differently.

**Dependencies and role.** M05, M08 and M17. Connects the sign quotient to the retained logical instrument.

**Conceptual connection.** X-stabilizer changes can contribute a branch phase, while a hidden logical X conjugation reverses the coherent logical Z branch angle.

**Read.** [Three-qubit example](PRESKILL_BRIDGE.md#follow-one-syndrome-in-a-three-qubit-code), [Model](../science/model.md), [Address theorem](../science/address_theorem.md).

### M19 A bias cannot touch a change outside its support

**Central question.** When can two sign patterns keep their indistinguishability after controls are added?

**Understanding target.** Show how a flip that vanishes on every addressed site carries one effective-phase profile to the other for any choice of toggles and signed biases.

**Dependencies and role.** M10, M14 and M17–M18. Applies record equality to every allowed local setting.

**Conceptual connection.** A bias site is useful only through the linear constraints it imposes on previously invisible sign changes.

**Read.** [Support argument](PRESKILL_BRIDGE.md#locate-the-missing-sign-in-space), [Address theorem](../science/address_theorem.md).

### M20 Adaptive transcripts preserve the obstruction

**Central question.** Can earlier syndrome bits guide a controller out of the ambiguity?

**Understanding target.** Apply per-setting syndrome equality conditional on a shared prefix of an adaptive record. Explain why repeatedly choosing settings from the same observed data cannot distinguish the fixed hidden pair.

**Dependencies and role.** M09, M12, M14 and M19. Extends a one-round equality to complete transcripts.

**Conceptual connection.** The argument uses scalar syndrome effects, so differences in the logical state after an earlier round do not supply an extra classical signal.

**Read.** [Model](../science/model.md), [Address theorem](../science/address_theorem.md).

### M21 Find a hidden flip by binary duality

**Central question.** How can the absence of a logical Z support inside the addressed set yield an explicit rival?

**Understanding target.** Separate a logical Z word from the sum of the Z-check span and the words supported on the addressed set. Interpret the separating functional as the hidden flip mask.

**Dependencies and role.** M04–M05 and M17–M20. Supplies the converse for a fixed hardware layout.

**Conceptual connection.** The mask fixes the permitted controls, preserves all Z-stabilizer signs and changes the logical sign at once.

**Read.** [Preskill §7.14](https://www.preskill.caltech.edu/ph219/chap7_26_6A.pdf#page=49), [Support argument](PRESKILL_BRIDGE.md#locate-the-missing-sign-in-space), [Address theorem](../science/address_theorem.md).

### M22 Read a physical sign using a signed bias

**Central question.** Why does weighting a measured check by two random signs reveal the sign of a local drift?

**Understanding target.** Identify the mixed sine term in the cosine of the sum of the toggled unknown angle and the known bias. Track why it retains a known overall minus sign.

**Dependencies and role.** M10–M11, M13, M16 and M19. Gives the per-site measurement used for achievability.

**Conceptual connection.** The controller uses a standard check incident to the site. The signal depends on the physical phase calibration there.

**Read.** [Gate sequence and scores](PRESKILL_BRIDGE.md#extract-the-signs-with-the-usual-checks), [Calibration protocol](../science/protocol.md).

### M23 Probe all chosen sites in parallel

**Central question.** Can the same syndrome round support several site-specific sign estimates?

**Understanding target.** Assign independent bias signs to all addressed sites and form a separate score using the local toggle and bias signs for each site.

**Dependencies and role.** M07 and M22. Promotes the local estimator to a circuit for the layout.

**Conceptual connection.** Unobserved random signs at the other sites average away their sine contributions. The residual cosine factors are positive in the stipulated angle range.

**Read.** [Gate sequence and scores](PRESKILL_BRIDGE.md#extract-the-signs-with-the-usual-checks), [Calibration protocol](../science/protocol.md).

### M24 Combine site signs with stabilizer signs

**Central question.** What does a solution of all the resulting binary equations represent?

**Understanding target.** Use the measured Z-check sign products and addressed site signs as equations for a physical sign pattern. Determine the residual solution space and connect it to an unchanged logical instrument.

**Dependencies and role.** M05 and M16–M18, M21–M23. Completes constructive recovery of the sign quotient.

**Conceptual connection.** An addressed logical Z representative forces agreement on the missing logical sign. Multiplying it by a Z check only uses products already measured.

**Read.** [Address theorem](../science/address_theorem.md), [Calibration protocol](../science/protocol.md).

### M25 Exact address count and layout

**Central question.** Why does the minimum number of trusted sites equal the Z distance?

**Understanding target.** Join the converse and achievability to state the if-and-only-if criterion for a set of sites. Separate membership in a complete logical support from having enough sites in total.

**Dependencies and role.** M05 and M20–M24. Integrates the central theorem.

**Conceptual connection.** Choosing the shortest logical representative attains the lower bound. A set of the same size can fail if it supports no representative.

**Read.** [Support argument](PRESKILL_BRIDGE.md#locate-the-missing-sign-in-space), [Address theorem](../science/address_theorem.md).

### M26 Rotate the patch into a concrete experiment

**Central question.** Where should the trusted phases be placed on the rotated surface code?

**Understanding target.** Identify the local weight-two and weight-four checks and follow the project layout to one shortest boundary-to-boundary logical Z string. Verify the parity assumptions behind the theorem.

**Dependencies and role.** M03, M05, M15 and M25. Applies the exact criterion to geometry.

**Conceptual connection.** A single logical string is a valid address set on the patch. Stabilizer covers and check circuits are supplied by the same layout.

**Read.** [Preskill §§7.18.2–7.18.4](https://www.preskill.caltech.edu/ph219/chap7_26_6A.pdf#page=60), [Address theorem](../science/address_theorem.md), [Calibration protocol](../science/protocol.md).

### M27 Count the circuit and its observations

**Central question.** What resources are charged when the bias stage is run?

**Understanding target.** Account for block preparation, two X-toggle layers, one drift interval, the signed phase layer, check ancillas and CNOT gates, and the classical parity scores.

**Dependencies and role.** M10–M12, M16 and M22–M26. Turns the proof into an executable procedure with costs.

**Conceptual connection.** Distinct address count controls which trusted phases exist. The shot bound controls how often a circuit using these controls actually runs.

**Read.** [Calibration protocol](../science/protocol.md).

### M28 Extraction noise and statistical cost

**Central question.** Which measurement imperfections preserve the signed scores?

**Understanding target.** Explain how Pauli extraction faults can attenuate parity means. Derive why a fixed coherent parity error below the positive cosine margin preserves the estimator signs.

**Dependencies and role.** M11, M16, M22–M23 and M27. Extends the observable calculation to the documented noise model.

**Conceptual connection.** A fixed coherent phase in the extraction circuit can itself supply a signed reference. Estimator robustness and transfer of the address converse therefore require separate arguments.

**Read.** [Extraction with faults](../science/extraction.md), [Calibration protocol](../science/protocol.md).

### M29 Finite evidence and mechanistic comparisons

**Central question.** What do analytic proof, enumeration and earlier studies each establish?

**Understanding target.** Use the finite code checks to validate implementation details and locate the primary literature on syndrome calibration and coherent sign ambiguities.

**Dependencies and role.** M18, M25–M28. Examines the evidence and positions the new result.

**Conceptual connection.** The general bound comes from binary support duality. Finite enumeration checks concrete codes and score formulas. Earlier calibration and fixed-sign examples supply prior mechanisms.

**Read.** [Address theorem](../science/address_theorem.md), [Calibration protocol](../science/protocol.md), [Related work](../references/RELATED_WORK.md).

### M30 The complete scientific account

**Central question.** How do the measurement, invisibility result and matching protocol fit together?

**Understanding target.** Explain how odd parity removes the logical sign from the syndrome distribution, how a logical support fixes that sign and how the two-stage circuit learns the useful sign quotient.

**Dependencies and role.** M01–M29. Synthesizes the project from the physical experiment through its implications and scope. Relate calibration to known-drift recovery and fault-transparent control on the same rotated patch.

**Conceptual connection.** The result specifies which trusted control sites are necessary and sufficient in the stated access model, provides a parallel attaining circuit and distinguishes spatial access from statistical and extraction costs. A calibrated phase-bias site counts an address, while the protected gate counts qubits per Hamiltonian term.

**Read.** [Model](../science/model.md), [Address theorem](../science/address_theorem.md), [Calibration protocol](../science/protocol.md), [Extraction with faults](../science/extraction.md), [Rotated-patch bridge](../science/protected_rotated_patch.md).

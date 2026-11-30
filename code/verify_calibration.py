#!/usr/bin/env python3
"""Verify the sign and bias formulas on three small CSS codes."""

from dataclasses import dataclass
from itertools import combinations
from math import cos, isclose, pi, prod, sin


TOLERANCE = 2e-12


def sites(mask):
    return [site for site in range(mask.bit_length()) if mask & (1 << site)]


def mask_of(indices):
    return sum(1 << index for index in indices)


def overlap(left, right):
    return (left & right).bit_count() % 2


def character(left, right):
    return -1 if overlap(left, right) else 1


def span(generators):
    """List binary linear combinations in coefficient-mask order."""
    words = [0]
    for generator in generators:
        words += [word ^ generator for word in words]
    return words


def close(actual, expected):
    assert isclose(actual, expected, abs_tol=TOLERANCE, rel_tol=0), (actual, expected)


@dataclass(frozen=True)
class CSSCode:
    name: str
    size: int
    x_checks: tuple[int, ...]
    z_checks: tuple[int, ...]
    logical_z: int


def rotated_distance_three():
    # Qubits are numbered left-to-right on each row, starting at the top.
    return CSSCode(
        "Rotated surface (distance 3)",
        9,
        (mask_of([0, 1, 3, 4]), mask_of([4, 5, 7, 8]), mask_of([6, 7]), mask_of([1, 2])),
        (mask_of([1, 2, 4, 5]), mask_of([3, 4, 6, 7]), mask_of([0, 3]), mask_of([5, 8])),
        mask_of([0, 1, 2]),
    )


class SyndromeSimulator:
    """Sum physical Pauli-error amplitudes into syndrome and logical cosets."""

    def __init__(self, code):
        self.code = code
        self.x_words = span(code.x_checks)
        self.z_words = span(code.z_checks)
        self.logical_z_words = {word ^ code.logical_z for word in self.z_words}
        assert len(set(self.x_words)) == len(self.x_words)
        assert len(set(self.z_words)) == len(self.z_words)
        assert len(code.x_checks) + len(code.z_checks) == code.size - 1
        assert not set(self.z_words) & self.logical_z_words
        assert all(overlap(x, z) == 0 for x in self.x_words for z in self.z_words)
        assert all(overlap(x, code.logical_z) == 0 for x in self.x_words)
        assert all(word.bit_count() % 2 == 0 for word in self.z_words)
        assert all(word.bit_count() % 2 == 1 for word in self.logical_z_words)

        labels = [self.syndrome_of(error) for error in range(1 << code.size)]
        self.corrections = [labels.index(label) for label in range(len(self.x_words))]
        self.branches = [
            (label * 2 + int(error ^ self.corrections[label] in self.logical_z_words))
            for error, label in enumerate(labels)
        ]

    def syndrome_of(self, error):
        return mask_of(i for i, check in enumerate(self.code.x_checks) if overlap(error, check))

    def kraus(self, angles):
        # The physical amplitude of a Z word comes from its own term in the product.
        amplitudes = [1.0 + 0.0j]
        for angle in angles:
            cosine = cos(angle)
            imaginary_sine = 1j * sin(angle)
            amplitudes = [cosine * value for value in amplitudes] + [
                imaginary_sine * value for value in amplitudes
            ]
        branches = [0.0j] * (2 * len(self.x_words))
        for amplitude, branch in zip(amplitudes, self.branches):
            branches[branch] += amplitude
        return list(zip(branches[::2], branches[1::2]))


def probabilities(kraus):
    return [abs(identity) ** 2 + abs(logical_z) ** 2 for identity, logical_z in kraus]


def parity_mean(law, label):
    return sum(character(outcome, label) * p for outcome, p in enumerate(law))


def analytical_moment(h, z_words, angles):
    def term(z):
        sign = (-1) ** (z.bit_count() // 2)
        return sign * prod(sin(2 * angles[site]) for site in sites(z)) * prod(
            cos(2 * angles[site]) for site in sites(h ^ z)
        )

    return sum(term(z) for z in z_words if h & z == z)


def set_angles(angles, flips):
    return [(-1 if flips & (1 << i) else 1) * angle for i, angle in enumerate(angles)]


def verify_passive(sim, angles):
    code = sim.code
    kernels, laws_by_flux = [], {}
    for flips in range(1 << code.size):
        signed = set_angles(angles, flips)
        kraus = sim.kraus(signed)
        law = probabilities(kraus)
        close(sum(law), 1)
        for identity, logical_z in kraus:
            close((identity.conjugate() * logical_z).real, 0)
        for label, h in enumerate(sim.x_words):
            close(parity_mean(law, label), analytical_moment(h, sim.z_words, signed))

        flux = tuple(overlap(flips, check) for check in code.z_checks)
        if flux in laws_by_flux:
            for actual, expected in zip(law, laws_by_flux[flux]):
                close(actual, expected)
        else:
            laws_by_flux[flux] = law
        kernels.append(kraus)

    assert len(laws_by_flux) == len(sim.z_words)
    for first, second in combinations(laws_by_flux.values(), 2):
        assert max(abs(p - q) for p, q in zip(first, second)) > TOLERANCE

    gauge = [q for q in range(1 << code.size) if all(not overlap(q, z) for z in code.z_checks)]
    for q in gauge:
        for correction, (identity, logical_z), (expected_i, expected_z) in zip(
            sim.corrections, kernels[q], kernels[0]
        ):
            assert abs(identity - character(q, correction) * expected_i) < TOLERANCE
            assert abs(logical_z - character(q, correction ^ code.logical_z) * expected_z) < TOLERANCE
    nontrivial_gauge = [q for q in gauge if overlap(q, code.logical_z)]
    return len(laws_by_flux), nontrivial_gauge


def verify_address_sets(sim, nontrivial_gauge):
    allowed = []
    for support in range(1 << sim.code.size):
        breaks_gauge = all(q & support for q in nontrivial_gauge)
        contains_logical = any(word & support == word for word in sim.logical_z_words)
        assert breaks_gauge == contains_logical
        if breaks_gauge:
            allowed.append(support)
    distance = min(word.bit_count() for word in sim.logical_z_words)
    smallest = [support for support in allowed if support.bit_count() == distance]
    assert not any(support.bit_count() < distance for support in allowed)
    assert len(smallest) == sum(word.bit_count() == distance for word in sim.logical_z_words)
    return distance, smallest


def with_readout_noise(law, rates):
    """Convolve the law with independently flipped classical check reports."""
    for bit, rate in enumerate(rates):
        law = [(1 - rate) * p + rate * law[outcome ^ (1 << bit)] for outcome, p in enumerate(law)]
    return law


def verify_scores(sim, unsigned_angles, addresses):
    code = sim.code
    angles = set_angles(unsigned_angles, mask_of(range(0, code.size, 2)))
    covers = [
        next((label, h) for label, h in enumerate(sim.x_words) if h & z == z)
        for z in code.z_checks
    ]
    x_check_lookup = [
        next(i for i, h in enumerate(code.x_checks) if h & (1 << e)) for e in addresses
    ]
    rates = [0.03 + 0.02 * i for i in range(len(code.x_checks))]
    baseline = [0.0] * len(covers)
    biased = [0.0] * len(addresses)
    delta = pi / 8
    active = mask_of(addresses)
    toggles = range(1 << code.size)
    bias_words = span([1 << e for e in addresses])

    for flips in toggles:
        toggled = set_angles(angles, flips)
        law = with_readout_noise(probabilities(sim.kraus(toggled)), rates)
        for index, ((label, _), z) in enumerate(zip(covers, code.z_checks)):
            baseline[index] += character(flips, z) * parity_mean(law, label)

        for bias in bias_words:
            shifted = toggled.copy()
            for e in addresses:
                shifted[e] += character(bias, 1 << e) * delta
            law = with_readout_noise(probabilities(sim.kraus(shifted)), rates)
            for index, (e, check) in enumerate(zip(addresses, x_check_lookup)):
                biased[index] += character(flips ^ bias, 1 << e) * parity_mean(law, 1 << check)

    for ((label, h), z), score in zip(zip(covers, code.z_checks), baseline):
        factor = prod(1 - 2 * rates[i] for i in sites(label))
        close(score / len(toggles), factor * analytical_moment(h, [z], angles))
    for e, check, score in zip(addresses, x_check_lookup, biased):
        neighbors = code.x_checks[check] ^ (1 << e)
        expectation = -sin(2 * angles[e]) * sin(2 * delta)
        expectation *= prod(cos(2 * angles[i]) for i in sites(neighbors))
        expectation *= cos(2 * delta) ** (neighbors & active).bit_count()
        close(score / (len(toggles) * len(bias_words)), expectation * (1 - 2 * rates[check]))


def verify(code):
    sim = SyndromeSimulator(code)
    # Fixed inhomogeneous angle profile in radians, below pi/4.
    angles = [0.071, 0.083, 0.096, 0.11, 0.123, 0.145, 0.17, 0.198, 0.227][: code.size]
    classes, nontrivial_gauge = verify_passive(sim, angles)
    distance, smallest = verify_address_sets(sim, nontrivial_gauge)
    verify_scores(sim, angles, sites(smallest[0]))
    print(
        f"{code.name}: {1 << code.size} sign profiles, {len(sim.x_words)} syndromes, "
        f"passive classes = {classes}, minimum address sets = {len(smallest)}, d_Z = {distance}."
    )


def verify_coherent_extraction_counterexample(code):
    """A known phase fault after the drift can supply a signed reference."""
    sim = SyndromeSimulator(code)
    magnitudes = [0.071, 0.083, 0.096]
    offsets = [0.017, -0.023, 0.019]
    toggles = range(1 << code.size)
    check_for_site = [0, 0, 1]
    for profile in toggles:
        angles = set_angles(magnitudes, profile)
        scores = [0.0] * code.size
        for flips in toggles:
            toggled = set_angles(angles, flips)
            # These extraction offsets are fixed. No calibration bias is applied.
            shifted = [angle + offset for angle, offset in zip(toggled, offsets)]
            law = probabilities(sim.kraus(shifted))
            for site, check in enumerate(check_for_site):
                scores[site] += character(flips, 1 << site) * parity_mean(law, 1 << check)
        for site, (score, check) in enumerate(zip(scores, check_for_site)):
            remaining = code.x_checks[check] ^ (1 << site)
            target = -sin(2 * angles[site]) * sin(2 * offsets[site])
            target *= prod(cos(2 * angles[j]) * cos(2 * offsets[j]) for j in sites(remaining))
            close(score / len(toggles), target)
            assert (score * offsets[site] < 0) == (angles[site] > 0)
    print("Fixed coherent extraction offsets reveal all three signs with zero deliberate biases.")


if __name__ == "__main__":
    repetition = CSSCode("Phase-flip repetition", 3, (0b011, 0b110), (), 0b111)
    steane = (0b1111000, 0b1100110, 0b1010101)
    verify(repetition)
    verify(CSSCode("Steane", 7, steane, steane, 0b1111111))
    verify(rotated_distance_three())
    print("Direct amplitude sums agree with the parity, Walsh, and signed-bias formulas.")
    verify_coherent_extraction_counterexample(repetition)

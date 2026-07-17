"""Independent dimensional and numerical checks for the printed examples."""

from __future__ import annotations

import math
from dataclasses import dataclass


c = 299_792_458.0
h = 6.62607015e-34
e = 1.602176634e-19
G = 6.67430e-11
k_B = 1.380649e-23
m_e = 9.1093837e-31


@dataclass(frozen=True)
class Dim:
    """Dimensions as exponents of (mass, length, time)."""

    m: int = 0
    l: int = 0
    t: int = 0

    def __mul__(self, other: "Dim") -> "Dim":
        return Dim(self.m + other.m, self.l + other.l, self.t + other.t)

    def __truediv__(self, other: "Dim") -> "Dim":
        return Dim(self.m - other.m, self.l - other.l, self.t - other.t)

    def power(self, n: int) -> "Dim":
        return Dim(self.m * n, self.l * n, self.t * n)


M = Dim(m=1)
L = Dim(l=1)
T = Dim(t=1)
FORCE = M * L / T.power(2)
ENERGY = FORCE * L
MOMENTUM = M * L / T


def close(actual: float, expected: float, rel: float = 2e-4) -> None:
    assert math.isclose(actual, expected, rel_tol=rel, abs_tol=0.0), (actual, expected)


def dimensional_checks() -> None:
    assert M * (L / T.power(2)) == FORCE
    assert M * (L / T).power(2) == ENERGY
    assert M * L / T == MOMENTUM
    # E = h f: h has units energy*time, f has units 1/time.
    assert ENERGY * T / T == ENERGY


def numerical_checks() -> None:
    g = 9.80665
    v0 = 18.0
    theta = math.radians(42.0)
    range_m = v0**2 * math.sin(2 * theta) / g
    close(range_m, 32.8578, rel=3e-4)

    gravitational_energy = 0.20 * g * 3.0
    close(gravitational_energy, 5.88399, rel=2e-5)

    rc = 4.0 * 2.0e-6
    close(rc, 8.0e-6, rel=1e-12)

    gamma = 1.0 / math.sqrt(1.0 - 0.998**2)
    lifetime = gamma * 2.20e-6
    close(gamma, 15.8193, rel=2e-4)
    close(lifetime, 3.480e-5, rel=2e-4)

    photon_frequency = c / (500e-9)
    close(photon_frequency, 5.99584916e14, rel=2e-8)

    photon_energy_ev = h * c / (500e-9) / e
    close(photon_energy_ev, 2.47968397, rel=2e-8)

    remaining = 0.5 ** (24.0 / 8.0)
    close(remaining, 0.125, rel=1e-12)

    solar_mass = 1.99e30
    schwarzschild_km = 2 * G * solar_mass / c**2 / 1000
    close(schwarzschild_km, 2.954, rel=3e-3)

    ground_energy = math.pi**2 * (h / (2 * math.pi)) ** 2 / (2 * m_e * (1e-9) ** 2)
    close(ground_energy / e, 0.376, rel=2e-3)


if __name__ == "__main__":
    dimensional_checks()
    numerical_checks()
    print("all dimensional and numerical checks passed")

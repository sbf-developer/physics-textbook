"""Small, reproducible figures used by Physics from First Principles.

The models are deliberately transparent rather than production-grade. Every
figure is generated from explicit SI quantities or dimensionless rescalings.
Run from the codebase root with:

    MPLCONFIGDIR=tmp_mpl python code/simulations.py
"""

from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np


ROOT = Path(__file__).resolve().parents[1]
FIGURES = ROOT / "figures"
FIGURES.mkdir(parents=True, exist_ok=True)


def projectile_and_oscillator() -> None:
    g = 9.80665
    v0 = 18.0
    theta = np.deg2rad(42.0)
    t_flight = 2 * v0 * np.sin(theta) / g
    t = np.linspace(0.0, t_flight, 400)
    x = v0 * np.cos(theta) * t
    y = v0 * np.sin(theta) * t - 0.5 * g * t**2

    t2 = np.linspace(0.0, 2 * np.pi * 3, 400)
    x2 = np.cos(t2)
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10, 3.8), constrained_layout=True)
    ax1.plot(x, y, color="#145A86", lw=2.2)
    ax1.set(xlabel="horizontal position (m)", ylabel="height (m)", title="projectile model")
    ax1.grid(alpha=0.2)
    ax2.plot(t2, x2, color="#1B7F79", lw=2.2)
    ax2.axhline(0, color="#172033", lw=0.7)
    ax2.set(xlabel="dimensionless time", ylabel="displacement", title="harmonic oscillator")
    ax2.grid(alpha=0.2)
    fig.savefig(FIGURES / "projectile_oscillator.pdf", bbox_inches="tight")
    plt.close(fig)


def thermal_and_wave() -> None:
    # Maxwell speed distribution in dimensionless units with k_B T / m = 1.
    v = np.linspace(0, 4.0, 500)
    f = np.sqrt(2 / np.pi) * v**2 * np.exp(-v**2 / 2)
    x = np.linspace(0, 2 * np.pi, 500)
    y = np.sin(2 * x)
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10, 3.8), constrained_layout=True)
    ax1.plot(v, f, color="#8A4F7D", lw=2.2)
    ax1.fill_between(v, f, color="#8A4F7D", alpha=0.12)
    ax1.set(xlabel="speed / sqrt(k_B T / m)", ylabel="relative probability density", title="Maxwell speed distribution")
    ax1.grid(alpha=0.2)
    ax2.plot(x, y, color="#D06B34", lw=2.2)
    ax2.axhline(0, color="#172033", lw=0.7)
    ax2.set(xlabel="position / wavelength", ylabel="field amplitude", title="travelling-wave snapshot")
    ax2.grid(alpha=0.2)
    fig.savefig(FIGURES / "thermal_and_wave.pdf", bbox_inches="tight")
    plt.close(fig)


if __name__ == "__main__":
    projectile_and_oscillator()
    thermal_and_wave()
    print(f"wrote figures to {FIGURES}")

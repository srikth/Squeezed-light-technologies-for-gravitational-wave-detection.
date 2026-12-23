
import numpy as np
import matplotlib.pyplot as plt

HBAR = 1.054571817e-34
L, M = 4000.0, 40.0            # arm length (m), mirror mass (kg)
F_CAV = 450.0                  # arm cavity bandwidth (Hz)
F_SQL = 50.0                   # frequency where shot = radiation pressure (Hz)


def coupling(f):
    """Optomechanical coupling K(f)."""
    return F_SQL**2 * (F_SQL**2 + F_CAV**2) / (f**2 * (f**2 + F_CAV**2))


def h_sql(f):
    return np.sqrt(8 * HBAR / (M * (2 * np.pi * f)**2 * L**2))


def strain_noise(f, mode="none", sqz_db=12.0, eta_in=0.9, eta_out=0.9):
    """Strain amplitude spectral density (1/sqrt(Hz)).
    mode: 'none', 'fixed' (phase squeezing) or 'dependent' (ideal rotation)."""
    k = coupling(f)
    r = 0.0 if mode == "none" else sqz_db * np.log(10) / 20
    low = eta_in * np.exp(-2 * r) + 1 - eta_in       # squeezed quadrature
    high = eta_in * np.exp(2 * r) + 1 - eta_in       # anti-squeezed quadrature
    if mode == "dependent":
        v_in = (1 + k**2) * low                      # squeezing follows K(f)
    else:
        v_in = k**2 * high + low
    s_h = h_sql(f)**2 / (2 * k) * (v_in + (1 - eta_out) / eta_out)
    return np.sqrt(s_h)


def inspiral_range(f, asd):
    """Relative range for a compact binary inspiral."""
    y = f**(-7 / 3) / asd**2
    return np.sqrt(np.sum((y[1:] + y[:-1]) / 2 * np.diff(f)))


def main():
    f = np.logspace(1, np.log10(5000), 1000)
    labels = {"none": "No squeezing", "fixed": "Fixed-angle squeezing",
              "dependent": "Frequency-dependent squeezing"}
    curves = {m: strain_noise(f, m) for m in labels}
    base = inspiral_range(f, curves["none"])

    print(f"{'Configuration':32s}{'30 Hz':>10s}{'1 kHz':>10s}{'Range':>8s}{'Volume':>8s}")
    for m, name in labels.items():
        ratio = inspiral_range(f, curves[m]) / base
        a30, a1k = strain_noise(np.array([30.0, 1000.0]), m)
        print(f"{name:32s}{a30:10.2e}{a1k:10.2e}{ratio:8.2f}{ratio**3:8.2f}")

    plt.figure(figsize=(9, 6))
    for m, name in labels.items():
        plt.loglog(f, curves[m], label=name)
    plt.loglog(f, h_sql(f), "k--", label="Standard quantum limit")
    plt.xlabel("Frequency (Hz)")
    plt.ylabel(r"Strain noise (1/$\sqrt{Hz}$)")
    plt.legend()
    plt.grid(True, which="both", alpha=0.3)
    plt.tight_layout()
    plt.savefig("squeezed_light_noise.png", dpi=150)
    plt.show()


if __name__ == "__main__":
    main()

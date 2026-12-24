# Squeezed-Light Technologies for Gravitational-Wave Detection

An original Python simulation developed by **Srikanth** modeling quantum optical noise in laser-interferometric gravitational-wave detectors (such as LIGO, Virgo, and KAGRA) and benchmarking **fixed-angle squeezing** and **frequency-dependent squeezing** against the **Standard Quantum Limit (SQL)**.



---

## 📌 Overview

The sensitivity of ground-based laser-interferometric gravitational-wave observatories is fundamentally bounded across their detection band (10 Hz to several kHz) by quantum fluctuations of the electromagnetic vacuum entering the interferometer's dark port:

* **Quantum Radiation Pressure Noise (QRPN):** Dominates at low frequencies (\(\propto 1/f^2\)), driven by amplitude quadrature fluctuations exerting fluctuating radiation pressure on the test-mass mirrors.
* **Photon Shot Noise:** Dominates at high frequencies (\(\propto f\) above the arm-cavity pole), driven by phase quadrature fluctuations during photodetection.
* **Standard Quantum Limit (SQL):** The minimum envelope formed by the trade-off between radiation pressure noise and shot noise in a conventional coherent-state interferometer.

This simulation models the strain noise Amplitude Spectral Density (ASD) in units of \(1/\sqrt{\text{Hz}}\) across four regimes:

1. **No Squeezing (Coherent Vacuum):** Standard quantum noise curve tangent to the SQL around ~ 60–80 Hz.
2. **Fixed-Angle Squeezing (Phase Squeezing):** Suppresses high-frequency shot noise above ~ 100 Hz at the cost of amplifying low-frequency quantum radiation pressure noise.
3. **Frequency-Dependent Squeezing (Filter Cavity):** Rotates the squeezing ellipse as a function of frequency (e.g., via an optical filter cavity) to achieve broadband noise reduction—suppressing radiation pressure noise at low frequencies and shot noise at high frequencies simultaneously, beating the SQL across the mid-band.
4. **Standard Quantum Limit (SQL):** Theoretical benchmark scaling as \(h_{\text{SQL}}(f) \propto 1/f\).

---

## 📊 Simulation Results

The generated ASD plot (10 Hz to 5 kHz) demonstrates the quantum noise trade-offs in a Fabry–Pérot Michelson interferometer:

* **Low-Frequency Regime (10–60 Hz):** Fixed-angle phase squeezing degrades strain sensitivity relative to the unsqueezed baseline due to increased radiation pressure back-action, whereas frequency-dependent squeezing reduces noise below the unsqueezed curve.
* **Mid-Frequency Band (~ 20–130 Hz):** Frequency-dependent squeezing surpasses the **Standard Quantum Limit (dashed black curve)**, reaching a minimum strain noise near \(\sim 1.4 \times 10^{-24}\text{ Hz}^{-1/2}\).
* **High-Frequency Regime (> 200 Hz):** Both fixed-angle and frequency-dependent squeezing converge to provide uniform shot-noise suppression relative to the unsqueezed interferometer.

---

## 🛠️ Tech Stack & Dependencies

* **Numerical & Scientific Computing:** `NumPy`, `SciPy` (input-output formalism, transfer functions, Kimble factor / optomechanical coupling)
* **Visualization:** `Matplotlib` (log-log ASD plotting)

---

## 🚀 Getting Started

### Installation
Clone the repository and install the required Python packages:

```bash
git clone https://github.com<your-username>/Squeezed-light-technologies-for-gravitational-wave-detection.git
cd Squeezed-light-technologies-for-gravitational-wave-detection
pip install numpy scipy matplotlib
```

### Usage
Run the simulation script to compute the strain noise spectral densities and generate the comparison plot:

```bash
python main.py
```

---

## 📂 Repository Structure

```text
├── assets/                  # Generated simulation figures
├── src/
│   ├── quantum_noise.py     # Interferometer input-output relations, Kimble coupling, and SQL calculation
│   └── filter_cavity.py     # Frequency-dependent squeeze-angle rotation model
├── main.py                  # Main script generating the strain noise ASD plot
├── requirements.txt         # Python dependencies
└── README.md                # Documentation
```

---

## 📚 Background References

1. Caves, C. M. (1981). *Quantum-mechanical noise in an interferometer*. Physical Review D, 23(8), 1693.
2. Kimble, H. J., Levin, Y., Matsko, A. B., Thorne, K. S., & Vyatchanin, S. P. (2001). *Conversion of conventional gravitational-wave interferometers into quantum nondemolition interferometers by modifying their input and/or output optics*. Physical Review D, 65(2), 022002.
3. McCuller, L., et al. (2020). *Frequency-Dependent Squeezing for Advanced LIGO*. Physical Review Letters, 124(17), 171102.

---

## 👤 Author

**Srikanth**  
* Original simulation design, implementation, and results.


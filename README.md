# Turbojet-Engine-Cycle-Analysis
Preliminary thermodynamic cycle analysis of a turbojet engine using Brayton cycle principles.
# Single-Spool Turbojet Thermodynamic Cycle Study

**Role:** Propulsion Systems Intern  
**Focus:** Preliminary 1D Gas Turbine Cycle Modeling & Parametric Performance Analysis  

---

## Overview
This repository documents a 16-week engineering study of a dry, single-spool, axial-flow turbojet engine operating on the open Brayton cycle. The project progresses from an ideal cold-air standard baseline to a real-cycle thermodynamic model incorporating component polytropic efficiencies, combustor stagnation pressure losses, variable specific heats $c_p(T)$ and $\gamma(T)$, and choked exhaust nozzle physics.

## Engineering Scope & Baseline Parameters
* **Engine Architecture:** Single-spool axial turbojet (Stations 0 to 9 per SAE AS755)
* **Design Point:** Cruise at $10,668\text{ m}$ ($35,000\text{ ft}$) ISA, $M_0 = 0.85$ (with Sea-Level Static check)
* **Baseline Cycle Inputs:**
  * Compressor Pressure Ratio ($\pi_c$): $12.0$ (Parametric sweep: $4.0\text{ to }30.0$)
  * Turbine Inlet Temperature ($T_{04}$): $1,400\text{ K}$ (Parametric sweep: $1,100\text{ to }1,700\text{ K}$)
  * Compressor & Turbine Polytropic Efficiencies: $e_c = 0.88$, $e_t = 0.89$
  * Combustor Pressure Loss ($\Delta P_b / P_{03}$): $4.0\%$, Combustion Efficiency ($\eta_b$): $0.99$

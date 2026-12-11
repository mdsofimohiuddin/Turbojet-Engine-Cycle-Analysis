#week 1 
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
 
* # Turbojet Engine Cycle & Thrust Analysis

**Intern:** Mohammed Sofi Mohiuddin  
**Program:** Propulsion Systems Internship (Yuvå Intern)  
**Academic Affiliation:** B.Tech (Hons.) Aeronautical & Aerospace Engineering, MRCET  

---

## Project Overview
This repository contains thermodynamic Brayton cycle modeling, station-by-station performance analysis, and uninstalled thrust calculations for a single-spool, non-afterburning axial turbojet engine modeled under **SAE ARP 755A** station conventions (Stations 0 through 9).

---

## Repository Contents
* **`Week2_Turbojet_Thrust_Calculation_Report.docx`** — Complete Week 2 technical deliverable featuring governing equations, a step-by-step hand calculation trace for Sea-Level Static Takeoff, 4-regime validation tables, station temperature/pressure progression plots, parametric sensitivity sweeps ($\pi_c$ and $M_0$), and justified engineering assumptions.
* **`turbojet_thrust_solver.py`** — Reproducible two-zone calorically perfect gas Python solver ($\gamma_c = 1.40, c_{p,c} = 1.005\text{ kJ/kg}\cdot\text{K}$ for cold sections; $\gamma_t = 1.33, c_{p,t} = 1.148\text{ kJ/kg}\cdot\text{K}$ for hot sections) used to compute station properties, nozzle choking, net thrust, specific thrust, and TSFC.

---

## Week 2 Key Results Summary

| Operating Case | Altitude / Mach | $\pi_c$ | $T_{t4}$ (K) | Airflow (kg/s) | Net Thrust $F$ (kN) | Specific Thrust $F_s$ (N·s/kg) | TSFC (g/kN·s) |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **Case 1: SLS Takeoff (Real)** | 0 m / $M_0 = 0.00$ | 12.0 | 1450 | 45.0 | **39.73 kN** | 882.82 | 28.55 |
| **Case 2: SLS Ideal Reference** | 0 m / $M_0 = 0.00$ | 12.0 | 1450 | 45.0 | **43.29 kN** | 962.03 | 27.05 |
| **Case 3: Subsonic Cruise** | 8,000 m / $M_0 = 0.78$ | 12.0 | 1400 | 28.0 | **19.94 kN** | 712.26 | 35.12 |
| **Case 4: Transonic Cruise** | 11,000 m / $M_0 = 0.85$ | 14.0 | 1450 | 22.0 | **16.56 kN** | 752.78 | 35.49 |

---

## How to Run the Python Solver
Ensure Python 3 is installed, then run:
```bash
python turbojet_thrust_solver.py

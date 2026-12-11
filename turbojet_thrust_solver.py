# Turbojet Station-by-Station Cycle & Thrust Solver (Week 2 Deliverable)
# Intern: Mohammed Sofi Mohiuddin
# Repository: https://github.com/mdsufimohiuddin/Turbojet-Engine-Cycle-Analysis

import math


def solve_turbojet(
    M0: float,
    T0: float,
    P0_kpa: float,
    pi_c: float,
    Tt4: float,
    m_dot_air: float,
    QR: float = 43000.0,
    eta_d: float = 0.98,
    eta_c: float = 0.87,
    eta_b: float = 0.99,
    pi_b: float = 0.96,
    eta_t: float = 0.90,
    eta_m: float = 0.995,
    eta_n: float = 0.98,
):
    """
    Computes station-by-station properties and thrust metrics for a single-spool,
    non-afterburning turbojet engine using a two-zone calorically perfect gas model.

    Returns a dictionary of station values, net thrust (N and kN), specific thrust,
    and TSFC (g/(kN*s)).
    """
    gamma_c, cp_c, R = 1.40, 1.005, 0.287  # Cold section (kJ/(kg*K))
    gamma_t, cp_t = 1.33, 1.148         # Hot section (kJ/(kg*K))

    # Station 0: Freestream
    a0 = math.sqrt(gamma_c * (R * 1000.0) * T0)
    V0 = M0 * a0

    # Station 2: Diffuser / Inlet exit
    Tt2 = T0 * (1.0 + 0.5 * (gamma_c - 1.0) * (M0 ** 2))
    pi_r = (1.0 + 0.5 * (gamma_c - 1.0) * (M0 ** 2)) ** (gamma_c / (gamma_c - 1.0))
    Pt2 = P0_kpa * pi_r * eta_d

    # Station 3: Compressor exit
    Pt3 = Pt2 * pi_c
    tau_c_ideal = pi_c ** ((gamma_c - 1.0) / gamma_c)
    Tt3 = Tt2 * (1.0 + (tau_c_ideal - 1.0) / eta_c)
    w_c = cp_c * (Tt3 - Tt2)

    # Station 4: Combustor exit
    Pt4 = Pt3 * pi_b
    f = (cp_t * Tt4 - cp_c * Tt3) / (eta_b * QR - cp_t * Tt4)
    m_dot_fuel = f * m_dot_air
    m_dot_gas = m_dot_air * (1.0 + f)

    # Station 5: Turbine exit
    dTt_turb = w_c / (eta_m * (1.0 + f) * cp_t)
    Tt5 = Tt4 - dTt_turb
    Tt5s = Tt4 - dTt_turb / eta_t
    pi_t = (Tt5s / Tt4) ** (gamma_t / (gamma_t - 1.0))
    Pt5 = Pt4 * pi_t

    # Station 9: Convergent nozzle exit
    pi_crit = ((gamma_t + 1.0) / 2.0) ** (gamma_t / (gamma_t - 1.0))
    npr = Pt5 / P0_kpa

    if npr >= pi_crit:
        choked = True
        M9 = 1.0
        P9_kpa = Pt5 / pi_crit
        T9 = Tt5 * (2.0 / (gamma_t + 1.0))
        V9 = math.sqrt(2.0 * eta_n * (cp_t * 1000.0) * (Tt5 - T9))
    else:
        choked = False
        P9_kpa = P0_kpa
        T9s = Tt5 * ((P9_kpa / Pt5) ** ((gamma_t - 1.0) / gamma_t))
        T9 = Tt5 - eta_n * (Tt5 - T9s)
        V9 = math.sqrt(2.0 * (cp_t * 1000.0) * (Tt5 - T9))
        a9 = math.sqrt(gamma_t * (R * 1000.0) * T9)
        M9 = V9 / a9

    rho9 = (P9_kpa * 1000.0) / ((R * 1000.0) * T9)
    A9 = m_dot_gas / (rho9 * V9)

    F_mom_N = m_dot_gas * V9 - m_dot_air * V0
    F_press_N = (P9_kpa - P0_kpa) * 1000.0 * A9
    F_net_N = F_mom_N + F_press_N
    F_net_kN = F_net_N / 1000.0
    Fs = F_net_N / m_dot_air
    tsfc_g_kNs = (m_dot_fuel / F_net_N) * 1e6

    return {
        "V0_m_s": V0,
        "Tt2_K": Tt2,
        "Pt2_kPa": Pt2,
        "Tt3_K": Tt3,
        "Pt3_kPa": Pt3,
        "w_c_kJ_kg": w_c,
        "Pt4_kPa": Pt4,
        "f": f,
        "m_dot_fuel_kg_s": m_dot_fuel,
        "m_dot_gas_kg_s": m_dot_gas,
        "Tt5_K": Tt5,
        "Pt5_kPa": Pt5,
        "npr": npr,
        "pi_crit": pi_crit,
        "choked": choked,
        "M9": M9,
        "P9_kPa": P9_kpa,
        "T9_K": T9,
        "V9_m_s": V9,
        "A9_m2": A9,
        "F_mom_kN": F_mom_N / 1000.0,
        "F_press_kN": F_press_kN / 1000.0,
        "F_net_kN": F_net_kN,
        "Fs_Ns_kg": Fs,
        "tsfc_g_kNs": tsfc_g_kNs,
    }


if __name__ == "__main__":
    test_cases = [
        ("Case 1: SLS Takeoff (Real)", 0.00, 288.15, 101.325, 12.0, 1450.0, 45.0),
        ("Case 3: Subsonic Cruise (8 km, M0=0.78)", 0.78, 236.15, 35.600, 12.0, 1400.0, 28.0),
        ("Case 4: Transonic Cruise (11 km, M0=0.85)", 0.85, 216.65, 22.632, 14.0, 1450.0, 22.0),
    ]
    for name, m0, t0, p0, pic, tt4, mdot in test_cases:
        res = solve_turbojet(m0, t0, p0, pic, tt4, mdot)
        print(
            f"{name} -> F_net={res['F_net_kN']:.2f} kN "
            f"(Mom={res['F_mom_kN']:.2f} kN, Press={res['F_press_kN']:.2f} kN), "
            f"Fs={res['Fs_Ns_kg']:.2f} N*s/kg, TSFC={res['tsfc_g_kNs']:.2f} g/(kN*s)"
        )

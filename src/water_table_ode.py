"""Model ODE sederhana tinggi muka air gambut (water table) dengan drainase dan hujan."""
import numpy as np


def simulate_water_table(days=365, rain_mm=None, params=None, y0=-0.6):
    """y = tinggi muka air relatif terhadap permukaan (m, negatif = di bawah permukaan)."""
    p = {"drainage_coeff": 0.55, "canal_level": -0.9, "et_mm": 3.2, "specific_yield": 0.12, **params}
    if rain_mm is None:
        t = np.arange(days)
        rain_mm = np.clip(6 + 5 * np.sin(2 * np.pi * t / 365), 0, None)
    rain = np.asarray(rain_mm, dtype=float)
    wt = np.zeros(days); y = y0
    for d in range(days):
        recharge = rain[d] / 1000.0 / p["specific_yield"]
        et = p["et_mm"] / 1000.0 / p["specific_yield"]
        drainage = p["drainage_coeff"] * max(0.0, (p["canal_level"] - y)) * 0.02
        dy = recharge - et - drainage + 0.05 * (p["canal_level"] - y)
        y = float(np.clip(y + dy, -2.5, 0.25))
        wt[d] = y
    return np.arange(days), wt


if __name__ == "__main__":
    _, wt = simulate_water_table()
    print("water table rerata (m):", round(float(wt.mean()), 3), "| minimum (m):", round(float(wt.min()), 3))

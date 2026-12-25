"""Menjalankan skenario restorasi gambut: baseline, pembasahan kanal, paludikultur."""
from pathlib import Path
import yaml
import numpy as np
from water_table_ode import simulate_water_table
from carbon_emission import daily_emission_t_co2e_per_ha

ROOT = Path(__file__).resolve().parents[1]


def run_scenario(name, params, days=365, rain_scale=1.0):
    t = np.arange(days)
    rain = np.clip(6 + 5 * np.sin(2 * np.pi * t / 365), 0, None) * rain_scale
    _, wt = simulate_water_table(days=days, rain_mm=rain, params=params)
    emis = daily_emission_t_co2e_per_ha(wt)
    return {"name": name, "wt": wt, "daily_co2e": emis, "mean_wt_m": float(wt.mean()),
            "annual_co2e_t_ha": float(emis.sum())}


def run_all(config_path=ROOT / "configs/peat_blocks.yaml"):
    cfg = yaml.safe_load(Path(config_path).read_text())
    block = cfg["block"]
    rain_scale = cfg.get("rain_scale", 1.0)
    results = []
    for sc in cfg["scenarios"]:
        params = {"canal_level": sc["canal_level"], "drainage_coeff": sc.get("drainage_coeff", 0.55),
                  "specific_yield": block["specific_yield"]}
        r = run_scenario(sc["name"], params, days=cfg.get("days", 365), rain_scale=rain_scale)
        results.append(r)
    return results


if __name__ == "__main__":
    for r in run_all():
        print(f"{r['name']:22s} | WT rerata {r['mean_wt_m']:.2f} m | emisi {r['annual_co2e_t_ha']:.1f} t CO2e/ha/thn")

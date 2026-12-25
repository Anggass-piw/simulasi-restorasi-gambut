"""Visualisasi muka air gambut dan emisi karbon antar skenario restorasi."""
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from scenario_runner import run_all

ROOT = Path(__file__).resolve().parents[1]


def plot_scenarios(out=ROOT / "restorasi_gambut.png"):
    results = run_all()
    fig, axes = plt.subplots(2, 1, figsize=(11, 7.5))
    colors = ["#8d6e63", "#1565c0", "#2e7d32"]
    for r, c in zip(results, colors):
        axes[0].plot(r["wt"], color=c, lw=1.8, label=f"{r['name']} (rerata {r['mean_wt_m']:.2f} m)")
        axes[1].plot(r["daily_co2e"].cumsum(), color=c, lw=1.8, label=f"{r['name']}: {r['annual_co2e_t_ha']:.1f} t CO2e/ha")
    axes[0].axhline(-0.4, color="red", ls="--", lw=1, label="ambang kritis -0.4 m")
    axes[0].set_ylabel("Muka air (m)"); axes[0].set_title("Dinamika Muka Air Gambut per Skenario"); axes[0].legend(fontsize=8); axes[0].grid(alpha=0.3)
    axes[1].set_ylabel("Emisi kumulatif (t CO2e/ha)"); axes[1].set_xlabel("Hari"); axes[1].legend(fontsize=8); axes[1].grid(alpha=0.3)
    fig.tight_layout(); fig.savefig(out, dpi=120); plt.close(fig)
    return out, results


if __name__ == "__main__":
    out, results = plot_scenarios()
    for r in results:
        print(f"{r['name']:22s}: {r['annual_co2e_t_ha']:.1f} t CO2e/ha/tahun")
    print("gambar:", out)

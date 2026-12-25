"""Estimasi emisi karbon dari kedalaman muka air gambut dan emisi CH4 saat tergenang."""
import numpy as np

EMISSION_FACTOR_T_C_HA_YR_PER_M = 9.5  # ton C/ha/tahun per meter kedalaman di bawah 0.4 m
CH4_FACTOR_T_C_HA_YR = 0.35


def co2_emission_t_c_per_ha(water_table_m, base_depth=0.4):
    """water_table_m negatif = di bawah permukaan. Emisi naik bila muka air > 0.4 m."""
    depth = np.maximum(0.0, -np.asarray(water_table_m) - base_depth)
    return depth * EMISSION_FACTOR_T_C_HA_YR_PER_M


def ch4_emission_t_c_per_ha(water_table_m):
    wet = np.maximum(0.0, np.asarray(water_table_m) + 0.05)
    return wet * CH4_FACTOR_T_C_HA_YR * 4.0


def daily_emission_t_co2e_per_ha(water_table_m, area_ha=1.0):
    co2 = co2_emission_t_c_per_ha(water_table_m)
    ch4 = ch4_emission_t_c_per_ha(water_table_m)
    t_c = (co2 + ch4) * area_ha
    return t_c * 44.0 / 12.0 / 365.0  # ton CO2e per hari


if __name__ == "__main__":
    for wt in (-1.2, -0.8, -0.4, 0.0):
        print("muka air", wt, "m -> emisi tahunan (t CO2e/ha):", round(float(daily_emission_t_co2e_per_ha(wt).sum() if hasattr(daily_emission_t_co2e_per_ha(wt), 'sum') else daily_emission_t_co2e_per_ha(wt) * 365), 2))

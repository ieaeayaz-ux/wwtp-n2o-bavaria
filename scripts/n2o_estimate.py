"""N2O emissions of Bavarian wastewater treatment plants for four emission factors.

Per plant: design capacity (PE) -> nitrogen load -> N2O-N (x emission factor)
-> N2O (x 44/28) -> CO2e (x GWP). Summed over Bavaria for each factor, to show
how much the choice of factor alone changes the estimate.

Input:   data/raw/klaeranlagen_epsg25832_shp/klaeranlagen_epsg25832.shp (LfU plant register)
Outputs: results/n2o_per_plant.csv, results/n2o_bavaria_total.csv
Note: design capacity overestimates the actual load; EEA UWWTD entering loads
will replace it for plants >= 2,000 PE.
"""
from pathlib import Path

import geopandas as gpd
import pandas as pd

REGISTER = "data/raw/klaeranlagen_epsg25832_shp/klaeranlagen_epsg25832.shp"

N_PER_PE_G_D = 11        # g N per PE per day, DWA-A 131
N2O_PER_N2O_N = 44 / 28  # molar mass ratio N2O / N2O-N
GWP_N2O = 273            # IPCC AR6, 100-year

# Share of influent N emitted as N2O-N
FACTORS = {
    "DANVA_2012": 0.0032,             # Danish standard method (implied, Marselisborg)
    "Germany NIR 2026 (implied)": 0.00555,  # 35 g N2O/person/yr ÷ (44/28) ÷ 4,015 g N/PE/yr; UBA NIR 2026, sec. 7.5.1.3.2, p. 832
    "Marselisborg_measured": 0.0073,  # sensor measurements, Marselisborg 2019
    "Danish_EPA": 0.0084,             # load-weighted mean of five Danish plants
    "IPCC_2019": 0.016,               # IPCC 2019 Refinement default
}

CHECK_BETR_NR = 5391        # Nuernberg I, 1,400,000 PE
CHECK_CO2E_T = 17_603       # hand calculation with the measured factor


def main():
    plants = gpd.read_file(REGISTER)[["betr_nr", "betr_name", "ausbaugr"]]
    plants = pd.DataFrame(plants).rename(columns={"ausbaugr": "pe"})
    plants["betr_nr"] = plants["betr_nr"].astype("int64")
    missing = int(plants["pe"].isna().sum())
    print(f"{len(plants)} plants, {missing} without capacity (excluded from totals)")

    # nitrogen load does not depend on the factor: compute once, in t N per year
    plants["n_load_t"] = plants["pe"] * N_PER_PE_G_D * 365 / 1_000_000
    for name, factor in FACTORS.items():
        plants[f"co2e_t_{name}"] = plants["n_load_t"] * factor * N2O_PER_N2O_N * GWP_N2O

    Path("results").mkdir(exist_ok=True)
    plants.to_csv("results/n2o_per_plant.csv", index=False)

    totals = pd.DataFrame({
        "factor": list(FACTORS),
        "emission_factor": list(FACTORS.values()),
        "co2e_t": [plants[f"co2e_t_{n}"].sum() for n in FACTORS],
    })
    totals["co2e_kt"] = (totals["co2e_t"] / 1000).round(1)
    totals.to_csv("results/n2o_bavaria_total.csv", index=False)
    print(f"Bavaria: {plants['pe'].sum():,.0f} PE, {plants['n_load_t'].sum():,.0f} t N per year")
    print(totals.to_string(index=False))

    check = plants.loc[plants["betr_nr"] == CHECK_BETR_NR].iloc[0]
    print(f"\nCheck {check['betr_name']}: {check['co2e_t_Marselisborg_measured']:,.0f} t CO2e "
          f"(hand calculation {CHECK_CO2E_T:,})")
    assert abs(check["co2e_t_Marselisborg_measured"] - CHECK_CO2E_T) < 1, "check failed"


if __name__ == "__main__":
    main()

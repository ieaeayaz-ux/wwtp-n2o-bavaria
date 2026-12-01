import geopandas as gpd
# 1. Load plant data
data/raw/klaeranlagen_epsg25832_shp/<klaeranlagen_epsg25832>.shp
    ["betr_nr", "betr_name", "ausbaugr"]
].rename(columns={"ausbaugr": "pe"})

# 2. Define constants and emission factors
N_PER_PE_PER_DAY_G = 11          # g total N per PE per day; DWA-A 131 design value
N2O_MOLAR_MASS_RATIO = 44 / 28   # N2O / N2O-N, from molar masses
N2O_GWP_AR6 = 273                # IPCC AR6 100-year GWP for N2O

factors = {
    "DANVA_2012": 0.0032,
    "Marselisborg_measured": 0.0073,
    "Danish_EPA": 0.0084,
    "IPCC_2019": 0.016,
}

# 3. Calculate annual nitrogen load once, then N2O and CO2e per factor
gdf["n_load_t"] = gdf["pe"] * N_PER_PE_PER_DAY_G * 365 / 1_000_000

for name, factor in factors.items():
    gdf[f"n2o_n_t_{name}"] = gdf["n_load_t"] * factor
    gdf[f"n2o_t_{name}"] = gdf[f"n2o_n_t_{name}"] * N2O_MOLAR_MASS_RATIO
    gdf[f"co2e_t_{name}"] = gdf[f"n2o_t_{name}"] * N2O_GWP_AR6

# 4. Save per-plant results and state totals
gdf.to_csv("results/n2o_per_plant.csv", index=False)

co2e_columns = [f"co2e_t_{name}" for name in factors]
totals = gdf[co2e_columns].sum().to_frame("co2e_t")
totals.index = totals.index.str.replace("co2e_t_", "")
totals.to_csv("results/n2o_bavaria_total.csv")

# 5. Check Nürnberg I by its unique plant ID
nuernberg_i = gdf.loc[gdf["betr_nr"] == 5391]
expected_co2e_t = (
    nuernberg_i["pe"].iloc[0]
    * N_PER_PE_PER_DAY_G * 365 / 1_000_000
    * factors["Marselisborg_measured"]
    * N2O_MOLAR_MASS_RATIO
    * N2O_GWP_AR6
)

assert len(nuernberg_i) == 1
assert abs(nuernberg_i["co2e_t_Marselisborg_measured"].iloc[0] - expected_co2e_t) < 1e-6
print(nuernberg_i[["betr_nr", "betr_name", "pe", "co2e_t_Marselisborg_measured"]])

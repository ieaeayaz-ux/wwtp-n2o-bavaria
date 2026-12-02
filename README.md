## Question

How much nitrous oxide (N₂O) do Bavaria's municipal wastewater treatment plants emit, and how sensitive is that estimate to the emission factor used? N₂O is often the largest direct greenhouse-gas source at treatment plants, but most facilities do not measure it continuously. Instead, inventories commonly estimate it by applying an emission factor to the nitrogen load entering the treatment process.

This project estimates Bavaria-wide N₂O emissions using the LfU register of 2,137 municipal treatment plants and their design capacities. For each plant, design capacity in population equivalents is converted to an annual nitrogen load using 11 g N per PE per day (DWA-A 131), then multiplied by one of four published N₂O emission factors: the Danish standard method (0.32%), sensor measurements at Marselisborg, Aarhus (0.73%), a newer Danish EPA factor (0.84%) and the IPCC 2019 Refinement default (1.6%); see [wwtp-carbon-footprint](https://github.com/ieaeayaz-ux/wwtp-carbon-footprint) for how these factors were derived and tested. The resulting N₂O-N is converted to N₂O using the 44/28 molar-mass ratio and expressed as CO₂-equivalents using the IPCC AR6 100-year global-warming potential of 273.

## Data

| Data | Source | Licence | Use |
|---|---|---|---|
| Municipal wastewater treatment plants (2,137 plants, design capacity `ausbaugr` in PE) | Bayerisches Landesamt für Umwelt (LfU), Kommunale Kläranlagen, download service | CC BY 4.0 | nitrogen load per plant |
| N₂O emission factors | DANVA (2012); Faragò et al. (2022) supplementary data for Marselisborg; Danish EPA; IPCC 2019 Refinement, Vol. 5 Ch. 6 | as published | four factor scenarios |
| Nitrogen load per PE | DWA-A 131 (11 g N per PE per day) | standard | PE to nitrogen load |
| Global warming potential of N₂O | IPCC AR6, 100-year (273) | as published | N₂O to CO₂e |
| Actual entering loads (planned) | EEA, UWWTD data call 2023 | CC BY 4.0 | replaces design capacity for plants of 2,000 PE or more |

The LfU register is not stored in this repository (`data/raw/` is excluded); download it from the LfU and place it in `data/raw/klaeranlagen_epsg25832_shp/`. Datenquelle: Bayerisches Landesamt für Umwelt, www.lfu.bayern.de.




## First result


![N2O estimate for Bavaria by emission factor](figures/n2o_bavaria_factors.png)

Using design capacity, the estimated Bavarian total ranges from about 153 kt CO₂e per year with the DANVA 2012 factor (0.32%) to about 764 kt CO₂e per year with the IPCC 2019 default factor (1.6%). That is a fivefold difference arising solely from the choice of emission factor, before considering differences between plants, operating conditions, or measurement campaigns. The Marselisborg measured factor (0.73%) and the newer Danish factor (0.84%) produce intermediate estimates (349 and 401 kt CO₂e per year).

Plausibility check against the national inventory. Germany reports 1,131.75 kt CO₂e of N₂O from domestic wastewater for 2024, covering both plants and effluent (UBA, National Inventory Report 2026, p. 817). The plant part is calculated as population × 0.97 (share treated with denitrification) × 1.3 (industrial load) × 35 g N₂O per person per year (p. 832), which gives about 1,007 kt for Germany. Bavaria's population share of about 16% then gives about 161 kt from Bavarian plants. Per unit of nitrogen load (11 g N per PE per day), Germany's 35 g corresponds to 0.555% N₂O-N, between the DANVA (0.32%) and Marselisborg (0.73%) factors. Applying 0.555% to design capacity gives 265 kt, 1.65 times the inventory-based value. The difference comes from the activity data, since design capacity is larger than the load the plants actually receive. The next step is to replace design capacity with the entering loads reported to the EEA under the Urban Waste Water Treatment Directive

Roughly halving the 153 kt estimate brings it close to the inventory-based share, indicating that the calculation chain is internally consistent and that the main current uncertainty is the input load, not the arithmetic. The result is therefore twofold: if inventory assumptions are broadly correct, the IPCC default factor may overstate Bavarian N₂O emissions by about a factor of five; if plant-level measured factors such as Marselisborg's are more representative, the inventory may understate emissions by about a factor of two. Plant-level N₂O measurement is needed to distinguish between these possibilities.# wwtp-n2o-bavaria

The nitrogen load is concentrated in a few large plants: the 10 largest of 2,137 plants carry 28% of the Bavarian nitrogen load, the 50 largest 53% and the 100 largest 64%. Plant-level N₂O measurement at about 50 plants would therefore cover more than half of the load, which would narrow the factor range for most of the Bavarian total.

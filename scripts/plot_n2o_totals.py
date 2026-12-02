"""Figure: Bavarian N2O estimate for five emission factors, with the inventory reference.

Also prints how concentrated the nitrogen load is among the largest plants,
i.e. how much of the total a measurement campaign at the largest plants would cover.

Inputs:  results/n2o_bavaria_total.csv, results/n2o_per_plant.csv
Output:  figures/n2o_bavaria_factors.png
"""
from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd

REFERENCE_KT = 161  # Bavarian plants, inventory method: population share of UBA NIR 2026, p. 832
LABELS = {
    "DANVA_2012": "Danish standard method\n(0.32%)",
    "Germany_NIR_2026": "German inventory factor\n(0.555%)",
    "Marselisborg_measured": "Marselisborg, measured\n(0.73%)",
    "Danish_EPA": "Danish EPA\n(0.84%)",
    "IPCC_2019": "IPCC 2019 default\n(1.6%)",
}
BAR = "#257de0"
REF = "#666666"
TEXT = "#191919"
TEXT_SECONDARY = "#666666"


def concentration(per_plant):
    """Share of total nitrogen load in the largest plants."""
    load = per_plant.sort_values("n_load_t", ascending=False)["n_load_t"]
    total = load.sum()
    for n in (10, 50, 100):
        print(f"Largest {n:>3} plants: {100 * load.head(n).sum() / total:.0f}% of the nitrogen load")


def main():
    totals = pd.read_csv("results/n2o_bavaria_total.csv")
    concentration(pd.read_csv("results/n2o_per_plant.csv"))

    fig, ax = plt.subplots(figsize=(9, 5.6), dpi=200)
    y = range(len(totals))[::-1]
    ax.barh(list(y), totals["co2e_kt"], height=0.55, color=BAR, zorder=2)
    for yi, v in zip(y, totals["co2e_kt"]):
        ax.text(v + 12, yi, f"{v:,.0f} kt", va="center", fontsize=10, color=TEXT, zorder=4,
                bbox=dict(facecolor="white", edgecolor="none", pad=1.5))
    ax.set_yticks(list(y), [LABELS.get(f, f) for f in totals["factor"]], fontsize=9.5, color=TEXT)

    ax.axvline(REFERENCE_KT, color=REF, lw=1.5, ls="--", zorder=3)
    ax.text(REFERENCE_KT + 6, len(totals) - 0.45,
            "Inventory method, Bavarian plants\n(about 161 kt, UBA 2026)",
            fontsize=8.5, color=REF, va="bottom")

    ax.set_xlabel("kt CO₂e per year (design capacity, upper bound)", color=TEXT_SECONDARY, fontsize=9.5)
    ax.set_xlim(0, totals["co2e_kt"].max() * 1.15)
    ax.set_ylim(-0.6, len(totals) + 0.2)
    ax.grid(axis="x", color="#e5e5e5", lw=0.8, zorder=0)
    for s in ("top", "right", "left"):
        ax.spines[s].set_visible(False)
    ax.spines["bottom"].set_color("#cccccc")
    ax.tick_params(axis="y", length=0)
    ax.tick_params(axis="x", colors=TEXT_SECONDARY)

    fig.suptitle("N₂O from Bavaria's 2,137 wastewater treatment plants",
                 x=0.03, y=0.97, ha="left", fontsize=13, weight="bold", color=TEXT)
    fig.text(0.03, 0.9, "The choice of emission factor alone changes the estimate fivefold.",
             ha="left", fontsize=10, color=TEXT_SECONDARY)
    fig.text(0.03, 0.02, "Plant capacities: Bayerisches Landesamt für Umwelt, www.lfu.bayern.de (CC BY 4.0).\n"
             "11 g N/PE/d (DWA-A 131), GWP N₂O 273 (IPCC AR6). Reference: UBA National Inventory Report 2026.",
             ha="left", fontsize=7, color=TEXT_SECONDARY)
    fig.subplots_adjust(left=0.24, right=0.97, top=0.84, bottom=0.17)

    out = Path("figures/n2o_bavaria_factors.png")
    out.parent.mkdir(exist_ok=True)
    fig.savefig(out, facecolor="white")
    print(f"Saved {out}")


if __name__ == "__main__":
    main()

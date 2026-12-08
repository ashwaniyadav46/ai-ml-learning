"""Compare body mass across species in the Palmer Penguins sample."""
from pathlib import Path
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

root = Path(__file__).resolve().parent
raw = pd.read_csv(root / "penguins.csv", na_values=["NA"])
data = raw.dropna(subset=["species", "body_mass_g"])
summary = data.groupby("species")["body_mass_g"].agg(["count", "mean", "median"]).round(1)
summary.to_csv(root / "summary.csv")
print(f"Used {len(data)} of {len(raw)} observations.")
print(summary.to_string())
fig, ax = plt.subplots(figsize=(7, 4.2))
names = list(summary.index)
ax.boxplot([data.loc[data.species == name, "body_mass_g"] for name in names], patch_artist=True,
           boxprops={"facecolor": "#aed2c2"}, medianprops={"color": "#92462e", "linewidth": 2})
ax.set_xticks(range(1, len(names)+1), names)
ax.set_ylabel("Body mass (g)")
ax.set_title("Body mass by species in the Palmer Penguins sample")
ax.spines[["right","top"]].set_visible(False)
fig.tight_layout()
fig.savefig(root / "body-mass.png", dpi=140)

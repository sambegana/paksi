"""QA: true colour + NDWI>0 water outline for a reservoir month. Usage: qa_scene.py <reservoir> <YYYY-MM> [...]"""
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *
import pandas as pd
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
name = sys.argv[1]
meta = json.load(open(os.path.join(DATA, "masks", name, "meta.json"))); b = meta["bounds_utm"]
df = pd.read_csv(os.path.join(OUT, f"A_luas_air_{name}.csv"))
items = {i["id"]: i for i in search_items(name, None)}
region = np.load(os.path.join(DATA, "masks", name, "region.npy"))
months = sys.argv[2:]
fig, axs = plt.subplots(1, len(months), figsize=(5.2 * len(months), 5.6))
axs = np.atleast_1d(axs)
for ax, m in zip(axs, months):
    r = df[df.month == m].iloc[0]; it = items[r.scene_id]
    img = np.dstack([reflectance(it, k, b) for k in ("red", "green", "blue")])
    ax.imshow(np.nan_to_num(np.clip(img / 0.25, 0, 1) ** (1 / 1.6)), extent=(b[0], b[2], b[1], b[3]))
    g = reflectance(it, "green", b); n = reflectance(it, "nir", b)
    nd = (g - n) / (g + n)
    ax.contour(np.flipud((nd > 0) & region).astype(float), levels=[0.5], colors="cyan", linewidths=0.6,
               extent=(b[0], b[2], b[1], b[3]))
    ax.set_title(f"{m} ({r.date}) valid {r.valid_frac:.0%}\nNDWI>0: {r.ndwi0_ha:.1f} ha (raw {r.ndwi0_ha_raw:.1f})", fontsize=9)
    ax.set_xticks([]); ax.set_yticks([])
fig.suptitle(f"QA {name}: garis sian = batas NDWI>0 di area analisis", x=0.01, ha="left")
fig.tight_layout(); fn = os.path.join(BASE, "qa", f"qa_{name}_{'_'.join(months)}.png"); fig.savefig(fn, dpi=110); print(fn)

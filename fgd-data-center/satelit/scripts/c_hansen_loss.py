"""C: Annual tree-cover loss 2001-2024 (Hansen GFC v1.12) within 3 km buffers around Waduk Duriangkang
and Waduk Nongsa. Only windowed COG/HTTP range reads of lossyear + treecover2000 (10N_100E tile).
Loss counted where treecover2000 >= 30 % and lossyear in 1..24. Pixel area from latitude (geodesic)."""
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *
import pandas as pd
from pyproj import Geod
from rasterio.features import rasterize

URL = "https://storage.googleapis.com/earthenginepartners-hansen/GFC-2024-v1.12/Hansen_GFC-2024-v1.12_{}_10N_100E.tif"
BUF = 3000
osm = load_osm()
geod = Geod(ellps="WGS84")
rows = []; meta = {}
for name in ["duriangkang", "nongsa"]:
    poly = osm[OSM_IDS[name]]
    pu = to_utm(poly, 32648)
    ring_u = pu.buffer(BUF)                      # 3 km buffer incl. reservoir (water has no tree cover)
    tr = Transformer.from_crs(32648, 4326, always_xy=True)
    ring_ll = shp_transform(lambda x, y, z=None: tr.transform(x, y), ring_u)
    b = ring_ll.bounds
    with rasterio.Env(**GDAL_ENV):
        with rasterio.open(URL.format("lossyear")) as src:
            win = from_bounds(b[0], b[1], b[2], b[3], transform=src.transform).round_offsets().round_lengths()
            win = Window(win.col_off - 1, win.row_off - 1, win.width + 2, win.height + 2)
            ly = src.read(1, window=win); wtf = src.window_transform(win)
        with rasterio.open(URL.format("treecover2000")) as src:
            tc = src.read(1, window=win)
    mask = rasterize([(mapping(ring_ll), 1)], out_shape=ly.shape, transform=wtf, fill=0, dtype="uint8").astype(bool)
    # pixel area per row
    H, W = ly.shape; resx, resy = wtf.a, -wtf.e
    area_row = np.zeros(H)
    for r in range(H):
        lat_top = wtf.f - r * resy; x0 = wtf.c
        a, _ = geod.polygon_area_perimeter([x0, x0 + resx, x0 + resx, x0], [lat_top, lat_top, lat_top - resy, lat_top - resy])
        area_row[r] = abs(a) / 1e4
    area = np.repeat(area_row[:, None], W, axis=1)
    forest = mask & (tc >= 30)
    meta[name] = dict(buffer_area_ha=float(area[mask].sum()), treecover2000_ge30_ha=float(area[forest].sum()),
                      osm_reservoir_area_ha=pu.area / 1e4, window_lonlat=b, pixels=int(mask.sum()))
    for y in range(1, 25):
        rows.append(dict(buffer=name, year=2000 + y, loss_ha=float(area[forest & (ly == y)].sum()),
                         loss_ha_any_cover=float(area[mask & (ly == y)].sum())))
    np.savez_compressed(os.path.join(DATA, f"hansen_window_{name}.npz"), lossyear=ly, treecover2000=tc, mask=mask,
                        transform=np.array(wtf)[:6])
df = pd.DataFrame(rows)
df.to_csv(os.path.join(OUT, "C_hansen_loss_tahunan.csv"), index=False)
for n in meta:
    d = df[df.buffer == n]
    meta[n].update(total_loss_2001_2024_ha=float(d.loss_ha.sum()),
                   total_loss_2001_2012_ha=float(d[d.year <= 2012].loss_ha.sum()),
                   total_loss_2013_2024_ha=float(d[d.year >= 2013].loss_ha.sum()),
                   peak_years=d.sort_values("loss_ha", ascending=False).head(3)[["year", "loss_ha"]].values.tolist(),
                   loss_pct_of_2000_cover=float(100 * d.loss_ha.sum() / meta[n]["treecover2000_ge30_ha"]))
json.dump(meta, open(os.path.join(OUT, "C_hansen_ringkasan.json"), "w"), indent=1)
print(json.dumps(meta, indent=1))

# chart
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
TXT, TXT2, GRID = "#191919", "#666666", "#e6e6e6"
fig, axes = plt.subplots(2, 1, figsize=(11, 7.5), sharex=True)
titles = {"duriangkang": "Buffer 3 km sekitar Waduk Duriangkang", "nongsa": "Buffer 3 km sekitar Waduk Nongsa"}
for ax, n in zip(axes, ["duriangkang", "nongsa"]):
    d = df[df.buffer == n]
    ax.bar(d.year, d.loss_ha, color="#257de0", width=0.75)
    for _, r in d.sort_values("loss_ha", ascending=False).head(3).iterrows():
        ax.text(r.year, r.loss_ha, f"{r.loss_ha:.0f}", ha="center", va="bottom", fontsize=9, color=TXT)
    ax.set_title(f"{titles[n]} — total {d.loss_ha.sum():.0f} ha (2001–2024)", loc="left", fontsize=12, color=TXT)
    ax.set_ylabel("Kehilangan tutupan pohon (ha)", color=TXT2)
    ax.grid(axis="y", color=GRID); ax.set_axisbelow(True)
    for s in ["top", "right"]: ax.spines[s].set_visible(False)
axes[1].set_xlabel("Tahun", color=TXT2); axes[1].set_xticks(range(2001, 2025)); axes[1].tick_params(axis="x", rotation=45)
fig.suptitle("Kehilangan tutupan pohon tahunan (Hansen GFC v1.12, tutupan 2000 ≥30%)", x=0.01, ha="left", fontsize=13, color=TXT)
fig.text(0.01, 0.005, "Sumber: Hansen/UMD/Google/USGS/NASA GFC-2024-v1.12. Buffer 3 km = proksi tangkapan air/hutan sekitar waduk, bukan batas hutan lindung resmi.",
         fontsize=8, color=TXT2)
fig.tight_layout(rect=(0, 0.02, 1, 0.97))
fig.savefig(os.path.join(OUT, "C_hansen_loss_batam.png"), dpi=150)

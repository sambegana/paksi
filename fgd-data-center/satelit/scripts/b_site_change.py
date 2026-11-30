"""B: Site change at Nongsa Digital Park, Kabil industrial estate, and Jl. Ir. H. Juanda (Jatiluhur).
1) scan SCL valid fraction for every scene over each site box;
2) true-colour snapshots (B04,B03,B02) for the earliest clear 2019 scene and the latest clear 2026 scene;
3) NDVI change: (a) snapshot pair, (b) robust per-pixel median NDVI of all usable 2019 vs 2026 scenes.
Vegetation->bare/built = NDVI_before >= 0.5 and NDVI drop > 0.3 and not water after (MNDWI <= 0)."""
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *
import pandas as pd
from concurrent.futures import ThreadPoolExecutor
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
from matplotlib.colors import ListedColormap

CLEAR = 0.98      # snapshot scenes: >= 98 % valid SCL pixels in box
MEDIAN_MIN = 0.6  # scenes used for robust median: >= 60 % valid pixels in box
VEG, DROP = 0.5, 0.3
TXT, TXT2 = "#191919", "#666666"
names = sys.argv[1:] or list(SITES)
results = {}
fnres = os.path.join(OUT, "B_ringkasan_situs.json")
if os.path.exists(fnres): results = json.load(open(fnres))

def rgb(item, b):
    arr = np.dstack([reflectance(item, k, b) for k in ("red", "green", "blue")])
    img = np.clip(arr / 0.25, 0, 1) ** (1 / 1.6)
    return np.nan_to_num(img, nan=0)

def ndvi_mndwi(item, b):
    r = reflectance(item, "red", b); n = reflectance(item, "nir", b); g = reflectance(item, "green", b)
    s = reflectance(item, "swir16", b)
    with np.errstate(invalid="ignore", divide="ignore"):
        return (n - r) / (n + r), (g - s) / (g + s)

for site in names:
    cfg = SITES[site]; epsg = EPSG[site]
    b = bbox_to_utm(cfg["bbox"], epsg)
    items = [i for i in search_items(site, cfg["bbox"]) if str(i["epsg"]).endswith(str(epsg)) and offset_unambiguous(i)]
    inv_fn = os.path.join(DATA, f"scene_inventory_{site}.csv")
    if os.path.exists(inv_fn):
        inv = pd.read_csv(inv_fn)
    else:
        def vf(it):
            try:
                v, _ = scl_valid(it, b); return dict(id=it["id"], datetime=it["datetime"], valid_frac=float(v.mean()))
            except Exception as e:
                print("ERR", it["id"], e); return dict(id=it["id"], datetime=it["datetime"], valid_frac=np.nan)
        with ThreadPoolExecutor(12) as ex: inv = pd.DataFrame(list(ex.map(vf, items)))
        inv = inv.sort_values("datetime"); inv.to_csv(inv_fn, index=False)
    byid = {i["id"]: i for i in items}
    inv = inv[inv.id.isin(byid)].copy(); inv["year"] = inv.datetime.str[:4].astype(int)

    def med_blue(iid):
        a = reflectance(byid[iid], "blue", b); return float(np.nanmedian(a))
    # latest clear 2026: among the last 4 scenes of 2026 with >=98 % valid pixels, take the least hazy
    # (lowest median B02); early: clear 2019 scene closest in day-of-year to it (limits seasonal/phenology bias)
    c26 = inv[(inv.year == 2026) & (inv.valid_frac >= CLEAR)].sort_values("datetime").tail(4)
    if not len(c26): c26 = inv[inv.year == 2026].sort_values("valid_frac").tail(1)
    l_row = c26.iloc[int(np.argmin([med_blue(i) for i in c26.id]))]
    doy = lambda s: pd.Timestamp(s[:10]).dayofyear
    c19 = inv[(inv.year == 2019) & (inv.valid_frac >= CLEAR)].copy()
    if not len(c19): c19 = inv[inv.year.isin([2019, 2020])].sort_values("valid_frac").tail(3).copy()
    c19["dd"] = [min(abs(doy(x) - doy(l_row.datetime)), 365 - abs(doy(x) - doy(l_row.datetime))) for x in c19.datetime]
    c19 = c19.sort_values("dd").head(3)
    e_row = c19.iloc[int(np.argmin([med_blue(i) for i in c19.id]))]
    e_it, l_it = byid[e_row.id], byid[l_row.id]
    de, dl = e_row.datetime[:10], l_row.datetime[:10]
    img_e, img_l = rgb(e_it, b), rgb(l_it, b)
    for img, dt in [(img_e, de), (img_l, dl)]:
        plt.imsave(os.path.join(OUT, f"B_{site}_{dt}_truecolor.png"), img)
    ve, _ = scl_valid(e_it, b); vl, _ = scl_valid(l_it, b)
    nd_e, _ = ndvi_mndwi(e_it, b); nd_l, mw_l = ndvi_mndwi(l_it, b)
    ok = ve & vl & np.isfinite(nd_e) & np.isfinite(nd_l)
    loss_snap = ok & (nd_e >= VEG) & ((nd_l - nd_e) < -DROP) & ~(mw_l > 0)
    gain_snap = ok & (nd_l >= VEG) & ((nd_l - nd_e) > DROP)

    # robust medians
    def stack(year):
        ids = inv[(inv.year == year) & (inv.valid_frac >= MEDIAN_MIN)].id.tolist()
        def one(iid):
            it = byid[iid]; v, _ = scl_valid(it, b); nd, mw = ndvi_mndwi(it, b)
            nd[~v] = np.nan; mw[~v] = np.nan; return nd, mw
        with ThreadPoolExecutor(6) as ex: res = list(ex.map(one, ids))
        nd = np.nanmedian(np.stack([r[0] for r in res]), 0); mw = np.nanmedian(np.stack([r[1] for r in res]), 0)
        cnt = np.sum(np.isfinite(np.stack([r[0] for r in res])), 0)
        return nd, mw, len(ids), cnt
    import warnings; warnings.filterwarnings("ignore")
    m19, w19, n19, c19 = stack(2019); m26, w26, n26, c26 = stack(2026)
    okm = np.isfinite(m19) & np.isfinite(m26) & (c19 >= 3) & (c26 >= 3)
    loss_med = okm & (m19 >= VEG) & ((m26 - m19) < -DROP) & ~(w26 > 0)
    gain_med = okm & (m26 >= VEG) & ((m26 - m19) > DROP)
    newwater = okm & (w26 > 0) & ~(w19 > 0)
    ha = lambda m: round(float(m.sum()) / 100.0, 1)
    r = dict(label=cfg["label"], bbox_lonlat=cfg["bbox"], bounds_utm=b, epsg=epsg,
             box_area_ha=round((b[2] - b[0]) * (b[3] - b[1]) / 1e4, 1),
             early_scene=e_row.id, early_date=de, early_valid_frac=round(float(e_row.valid_frac), 3),
             late_scene=l_row.id, late_date=dl, late_valid_frac=round(float(l_row.valid_frac), 3),
             snapshot_valid_both_ha=ha(ok), snapshot_veg_to_bare_ha=ha(loss_snap), snapshot_bare_to_veg_ha=ha(gain_snap),
             snapshot_mean_ndvi_early=round(float(np.nanmean(nd_e[ok])), 3), snapshot_mean_ndvi_late=round(float(np.nanmean(nd_l[ok])), 3),
             median_scenes_2019=n19, median_scenes_2026=n26, median_valid_ha=ha(okm),
             median_veg_to_bare_ha=ha(loss_med), median_bare_to_veg_ha=ha(gain_med), median_new_water_ha=ha(newwater),
             median_veg_2019_ha=ha(okm & (m19 >= VEG)), median_veg_2026_ha=ha(okm & (m26 >= VEG)),
             median_mean_ndvi_2019=round(float(np.nanmean(m19[okm])), 3), median_mean_ndvi_2026=round(float(np.nanmean(m26[okm])), 3))
    results[site] = r
    print(site, json.dumps(r), flush=True)

    # 3-panel figure
    ext = (b[0], b[2], b[1], b[3])
    fig, axs = plt.subplots(1, 3, figsize=(16, 5.9))
    axs[0].imshow(img_e, extent=ext); axs[0].set_title(f"Sentinel-2 warna asli\n{de}", fontsize=11, color=TXT)
    axs[1].imshow(img_l, extent=ext); axs[1].set_title(f"Sentinel-2 warna asli\n{dl}", fontsize=11, color=TXT)
    gray = np.mean(img_l, axis=2)
    axs[2].imshow(gray, cmap="gray", extent=ext, vmin=0, vmax=1)
    ov = np.zeros(loss_med.shape); ov[gain_med] = 1; ov[loss_med] = 2
    axs[2].imshow(np.ma.masked_equal(ov, 0), cmap=ListedColormap(["#00b894", "#ec4647"]), vmin=1, vmax=2,
                  extent=ext, interpolation="nearest")
    axs[2].set_title(f"Perubahan NDVI (median 2019 vs 2026)\nmerah: vegetasi→terbuka/terbangun {r['median_veg_to_bare_ha']} ha;"
                     f" hijau: sebaliknya {r['median_bare_to_veg_ha']} ha", fontsize=10, color=TXT)
    for a in axs:
        a.set_xticks([]); a.set_yticks([])
    lat = lambda v: f"{abs(v):.3f}°{'LU' if v >= 0 else 'LS'}"
    fig.suptitle(f"{cfg['label']} — kotak {lat(cfg['bbox'][1])} s/d {lat(cfg['bbox'][3])}, {cfg['bbox'][0]:.3f}–{cfg['bbox'][2]:.3f}°BT "
                 f"({r['box_area_ha']:.0f} ha)", x=0.01, ha="left", fontsize=13, color=TXT)
    fig.text(0.01, 0.01, f"Kriteria: NDVI awal ≥{VEG} dan penurunan NDVI >{DROP}, bukan air (MNDWI ≤0). Median dari {n19} citra 2019 dan {n26} citra 2026 "
             f"(≥{int(MEDIAN_MIN*100)}% piksel valid). Piksel 10 m. Sumber: Copernicus Sentinel-2 L2A via Element84 Earth Search.",
             fontsize=8, color=TXT2)
    fig.tight_layout(rect=(0, 0.03, 1, 0.95))
    fig.savefig(os.path.join(OUT, f"B_{site}_perbandingan.png"), dpi=140); plt.close(fig)
    json.dump(results, open(fnres, "w"), indent=1, default=str)

rows = [dict(site=k, **{kk: (json.dumps(vv) if isinstance(vv, (list, tuple)) else vv) for kk, vv in v.items()}) for k, v in results.items()]
pd.DataFrame(rows).to_csv(os.path.join(OUT, "B_perubahan_situs.csv"), index=False)

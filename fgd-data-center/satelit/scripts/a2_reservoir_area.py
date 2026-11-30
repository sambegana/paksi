"""A2: water area per selected monthly scene (from A1 masks), gap-filled with per-pixel water
occurrence; CSV + charts + QA maps + summary stats.
Usage: python a2_reservoir_area.py duriangkang nongsa jatiluhur"""
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *
import pandas as pd
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
import matplotlib.dates as mdates

VARS = ["ndwi0", "ndwi01", "mndwi0", "mndwi01"]
CORE_MIN = 0.8   # scenes detecting <80 % of the permanent-water core are flagged (haze/glint/bloom or real drying)
PRIMARY = os.environ.get("PRIMARY", "ndwi0")
LABEL = {"ndwi0": "NDWI > 0", "ndwi01": "NDWI > 0,1", "mndwi0": "MNDWI > 0", "mndwi01": "MNDWI > 0,1"}
TITLE = {"duriangkang": "Waduk Duriangkang (Batam)", "nongsa": "Waduk Nongsa (Batam)", "jatiluhur": "Waduk Jatiluhur (Purwakarta)"}
# Dry-season months used for highlighting/comparison (assumption, see RINGKASAN.md)
DRY = {"duriangkang": [6, 7, 8, 9], "nongsa": [6, 7, 8, 9], "jatiluhur": [6, 7, 8, 9, 10]}
TXT, TXT2, GRID = "#191919", "#666666", "#e6e6e6"
COL = {"ndwi0": "#257de0", "ndwi01": "#f47230", "mndwi0": "#00b894", "mndwi01": "#6a4ce2"}
summary = {}

for name in sys.argv[1:]:
    d = os.path.join(DATA, "masks", name)
    meta = json.load(open(os.path.join(d, "meta.json")))
    region = np.load(os.path.join(d, "region.npy"))
    sel = json.load(open(os.path.join(d, "selected.json")))
    inv = pd.read_csv(os.path.join(DATA, f"scene_inventory_{name}.csv")).set_index("id")
    shape = region.shape; n = region.size
    unpack = lambda a: np.unpackbits(a)[:n].reshape(shape).astype(bool)
    occ_w = {v: np.zeros(shape, np.uint16) for v in VARS}; occ_n = np.zeros(shape, np.uint16)
    scenes = []
    for iid in sel:
        z = np.load(os.path.join(d, iid + ".npz"))
        valid = unpack(z["valid"]); occ_n += valid
        ws = {v: unpack(z[v]) for v in VARS}
        for v in VARS: occ_w[v] += ws[v]
        scenes.append((iid, valid, ws))
    occ = {v: np.where(occ_n > 0, occ_w[v] / np.maximum(occ_n, 1), 0) for v in VARS}
    # core-water consistency test: pixels that are water in >=90 % of all selected scenes (per index)
    core = {v: region & (occ_n >= 10) & (occ[v] >= 0.9) for v in VARS}
    rows = []
    for iid, valid, ws in scenes:
        r = dict(reservoir=name, month=inv.loc[iid, "datetime"][:7], date=inv.loc[iid, "datetime"][:10], scene_id=iid,
                 valid_frac=round(float(inv.loc[iid, "valid_frac"]), 4))
        gap = region & ~valid
        for v in VARS:
            raw = ws[v].sum() / 100.0                       # 10 m pixel = 100 m2 = 0.01 ha
            fill = (gap & (occ[v] >= 0.5)).sum() / 100.0
            r[f"{v}_ha_raw"] = round(raw, 2); r[f"{v}_ha"] = round(raw + fill, 2)
        for v in ("ndwi0", "mndwi0"):
            cv = core[v] & valid
            r[f"core_detect_{v}"] = round(float((ws[v] & cv).sum() / max(cv.sum(), 1)), 3)
        r["blue_med"] = inv.loc[iid, "blue_med"]
        rows.append(r)
    df = pd.DataFrame(rows)
    df["suspect"] = (df[[f"core_detect_{v}" for v in ("ndwi0", "mndwi0")]].min(axis=1) < CORE_MIN)
    qa_fn = os.path.join(BASE, "qa", "qa_keputusan.csv")
    if os.path.exists(qa_fn):   # manual visual-QA decisions override the automatic flag
        q = pd.read_csv(qa_fn); q = q[q.reservoir == name]
        for _, qq in q.iterrows():
            df.loc[df.scene_id == qq.scene_id, "suspect"] = (qq.keputusan == "buang")
    df["use"] = ~df.suspect
    allm = pd.period_range("2019-01", "2026-11", freq="M").astype(str)
    df = pd.DataFrame({"month": allm}).merge(df, on="month", how="left")
    df["reservoir"] = name
    df["dry_season"] = pd.to_datetime(df.month).dt.month.isin(DRY[name])
    df["note"] = np.where(df.scene_id.isna(), "tidak ada citra dengan >=80% piksel valid",
                          np.where(df.suspect == True, "ditandai: inti air permanen <80% terdeteksi (kabut/awan tipis/kilau/keruh) - tidak dipakai di statistik", ""))
    df["use"] = df["use"].fillna(False).astype(bool)
    df.to_csv(os.path.join(OUT, f"A_luas_air_{name}.csv"), index=False)

    # ---- stats
    v = PRIMARY; s = df[df.use].copy(); s["yr"] = s.month.str[:4].astype(int)
    s["mo"] = s.month.str[5:7].astype(int)
    hist = s[(s.yr <= 2025)]; dry_hist = hist[hist.dry_season]; dry26 = s[(s.yr == 2026) & s.dry_season]
    st = dict(months_total=len(df), months_with_scene=int(df.scene_id.notna().sum()), months_flagged=int((df.suspect == True).sum()),
              flagged_months=df[df.suspect == True].month.tolist(), months_valid=int(len(s)), months_missing=int(df.scene_id.isna().sum()),
              missing_months=df[df.scene_id.isna()].month.tolist(),
              osm_polygon_ha=round(meta["osm_poly_area_ha"], 1), region_ha=round(meta["region_area_ha"], 1),
              bbox_lonlat=[round(x, 4) for x in meta["bbox_lonlat"]], buffer_m=meta["buffer_m"])
    for vv in VARS:
        col = f"{vv}_ha"
        e = dict(min=round(s[col].min(), 1), min_month=s.loc[s[col].idxmin(), "month"],
                 max=round(s[col].max(), 1), max_month=s.loc[s[col].idxmax(), "month"],
                 median_all=round(s[col].median(), 1), median_2019_2025=round(hist[col].median(), 1),
                 dry_median_2019_2025=round(dry_hist[col].median(), 1) if len(dry_hist) else None,
                 dry_2026_n=int(len(dry26)), dry_2026_months=dry26.month.tolist(),
                 dry_2026_mean=round(dry26[col].mean(), 1) if len(dry26) else None,
                 dry_2026_min=round(dry26[col].min(), 1) if len(dry26) else None)
        if len(dry26) and len(dry_hist):
            e["dry_2026_mean_pct_of_hist_dry_median"] = round(100 * dry26[col].mean() / dry_hist[col].median(), 1)
            e["dry_2026_min_pct_of_hist_dry_median"] = round(100 * dry26[col].min() / dry_hist[col].median(), 1)
            e["hist_dry_min"] = round(dry_hist[col].min(), 1)
            e["hist_dry_min_month"] = dry_hist.loc[dry_hist[col].idxmin(), "month"]
        # per-year dry-season means
        e["dry_mean_by_year"] = {int(y): round(g[col].mean(), 1) for y, g in s[s.dry_season].groupby("yr")}
        # 2026 month-by-month vs same-month median 2019-2025
        mm = {}
        for _, r in s[s.yr == 2026].iterrows():
            same = hist[hist.mo == r.mo][col]
            if len(same):
                mm[r.month] = dict(ha=round(r[col], 1), same_month_median_2019_2025=round(same.median(), 1),
                                   n_hist=int(len(same)), pct=round(100 * r[col] / same.median(), 1))
        e["2026_vs_same_month"] = mm
        st[vv] = e
    summary[name] = st

    # ---- chart
    fig, ax = plt.subplots(figsize=(12, 5.2))
    t = pd.to_datetime(df.month) + pd.Timedelta(days=14)
    for y in range(2019, 2027):
        m0, m1 = min(DRY[name]), max(DRY[name])
        ax.axvspan(pd.Timestamp(y, m0, 1), pd.Timestamp(y, m1, 1) + pd.offsets.MonthEnd(0), color="#efe7d6", lw=0, zorder=0)
    for vv, lw, ms, alpha in [("ndwi01", 1.2, 3, 0.9), ("mndwi0", 1.2, 3, 0.9), (PRIMARY, 2.0, 5, 1.0)]:
        if vv == PRIMARY and vv != "ndwi0": pass
        yv = df[f"{vv}_ha"].where(df.use)
        ax.plot(t, yv, "-", color=COL[vv], lw=lw, alpha=alpha, zorder=3 if vv == PRIMARY else 2)
        ax.plot(t, yv, "o", color=COL[vv], ms=ms, mec="white", mew=1, zorder=3 if vv == PRIMARY else 2,
                label=LABEL[vv] + (" (utama)" if vv == PRIMARY else ""))
    sus = df[df.suspect == True]
    ax.plot(pd.to_datetime(sus.month) + pd.Timedelta(days=14), sus[f"{PRIMARY}_ha"], "o", mfc="none", mec="#999999", ms=6,
            label="citra ditandai (tidak dipakai)", zorder=2)
    med = hist[f"{PRIMARY}_ha"].median()
    ax.axhline(med, color=TXT2, ls="--", lw=1, zorder=1)
    ax.text(pd.Timestamp("2026-12-10"), med, f"median 2019–2025\n({LABEL[PRIMARY]}): {med:,.1f} ha", va="bottom", ha="left",
            fontsize=8, color=TXT2, bbox=dict(fc="white", ec="none", pad=1))
    ax.set_xlim(pd.Timestamp("2018-12-01"), pd.Timestamp("2027-10-01"))
    miss = t[df.scene_id.isna()]
    ylo, yhi = ax.get_ylim()
    ax.plot(miss, np.full(len(miss), ylo + 0.02 * (yhi - ylo)), "|", color="#999999", ms=10, mew=1.5,
            label="bulan tanpa citra valid (≥80%)")
    ax.set_ylim(ylo, yhi)
    ax.set_title(f"Luas permukaan air {TITLE[name]} — Sentinel-2 L2A, 1 citra/bulan", loc="left", fontsize=13, color=TXT)
    ax.set_ylabel("Luas permukaan air (ha)", color=TXT2); ax.set_xlabel("Bulan", color=TXT2)
    ax.xaxis.set_major_locator(mdates.YearLocator()); ax.xaxis.set_major_formatter(mdates.DateFormatter("%Y"))
    ax.grid(axis="y", color=GRID); ax.set_axisbelow(True)
    for sp in ["top", "right"]: ax.spines[sp].set_visible(False)
    import matplotlib.patches as mpatches
    h, l = ax.get_legend_handles_labels()
    h.append(mpatches.Patch(color="#efe7d6")); l.append("musim kemarau (" + {"jatiluhur": "Jun–Okt", }.get(name, "Jun–Sep") + ", asumsi)")
    ax.legend(h, l, loc="upper center", bbox_to_anchor=(0.5, -0.13), ncol=4, fontsize=9, frameon=False)
    fig.text(0.01, 0.01, "Celah awan pada citra terpilih diisi dengan frekuensi kemunculan air per piksel (≥50%). Luas permukaan ≠ volume.",
             fontsize=8, color=TXT2)
    fig.tight_layout(rect=(0, 0.03, 0.97, 1))
    fig.savefig(os.path.join(OUT, f"A_grafik_luas_air_{name}.png"), dpi=150); plt.close(fig)

    # ---- QA map: water occurrence of primary index + OSM outline
    fig, ax = plt.subplots(figsize=(7, 7 * shape[0] / shape[1] + 0.6))
    b = meta["bounds_utm"]
    o = np.where(region & (occ_n > 0), occ[PRIMARY], np.nan)
    im = ax.imshow(o, extent=(b[0], b[2], b[1], b[3]), cmap="Blues", vmin=0, vmax=1)
    pu = to_utm(load_osm()[OSM_IDS[name]], meta["epsg"])
    geoms = getattr(pu, "geoms", [pu])
    for g in geoms:
        x, y = g.exterior.xy; ax.plot(x, y, color="#ec4647", lw=0.8)
    ax.set_title(f"{TITLE[name]}: frekuensi air ({LABEL[PRIMARY]}), {len(sel)} citra\nmerah = poligon OSM; area analisis = poligon + buffer {meta['buffer_m']} m",
                 fontsize=10, loc="left")
    ax.set_xlabel(f"UTM Easting (m), EPSG:{meta['epsg']}"); ax.set_ylabel("UTM Northing (m)")
    plt.colorbar(im, ax=ax, fraction=0.04, label="fraksi citra = air")
    fig.tight_layout(); fig.savefig(os.path.join(OUT, f"A_peta_frekuensi_air_{name}.png"), dpi=130); plt.close(fig)

fn = os.path.join(OUT, "A_ringkasan_statistik.json")
old = json.load(open(fn)) if os.path.exists(fn) else {}
old.update(summary); json.dump(old, open(fn, "w"), indent=1, default=str)
for k, v in summary.items():
    print(k, {kk: vv for kk, vv in v.items() if kk not in VARS and kk != "missing_months"})
    for vv in VARS:
        e = v[vv]; print("  ", vv, {kk: e[kk] for kk in e if kk not in ("2026_vs_same_month", "dry_mean_by_year")})
    print("   dry by year", v[PRIMARY]["dry_mean_by_year"]); print("   2026 vs same month", v[PRIMARY]["2026_vs_same_month"])

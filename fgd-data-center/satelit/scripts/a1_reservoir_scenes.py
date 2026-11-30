"""A1: per reservoir, scan all Sentinel-2 L2A scenes 2019-2026, compute SCL valid fraction in the
analysis region (OSM polygon buffered), pick per month the scene with the highest valid fraction
(>=80% required), read B03/B08/B11 windows and save water masks (packed bits) for step A2.
Usage: python a1_reservoir_scenes.py duriangkang|nongsa|jatiluhur"""
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *
import pandas as pd
from concurrent.futures import ThreadPoolExecutor

name = sys.argv[1]
BUF = {"duriangkang": 300, "nongsa": 250, "jatiluhur": 300}[name]
epsg = EPSG[name]
poly = load_osm()[OSM_IDS[name]]
poly_u = to_utm(poly, epsg)
region_u = poly_u.buffer(BUF)
bounds = snap_bounds(region_u.buffer(500).bounds, 20)
bbox_ll = utm_bounds_to_lonlat(bounds, epsg)
region = rasterize_geom(region_u, bounds)
outdir = os.path.join(DATA, "masks", name); os.makedirs(outdir, exist_ok=True)
json.dump(dict(name=name, epsg=epsg, bounds_utm=bounds, bbox_lonlat=bbox_ll, buffer_m=BUF,
               osm_poly_area_ha=poly_u.area / 1e4, region_area_ha=float(region.sum()) / 100,
               poly_centroid_lonlat=[poly.centroid.x, poly.centroid.y]),
          open(os.path.join(outdir, "meta.json"), "w"), indent=1)
np.save(os.path.join(outdir, "region.npy"), region)

items = search_items(name, bbox_ll)
items = [i for i in items if str(i["epsg"]).endswith(str(epsg)) and offset_unambiguous(i)]
inv_fn = os.path.join(DATA, f"scene_inventory_{name}.csv")
done = {}
if os.path.exists(inv_fn):
    done = {r.id: r for r in pd.read_csv(inv_fn).itertuples()}

def valid_frac(it):
    if it["id"] in done:
        return dict(id=it["id"], datetime=it["datetime"], tile_cloud=it["cloud"], valid_frac=done[it["id"]].valid_frac)
    try:
        v, _ = scl_valid(it, bounds)
        vf = float((v & region).sum() / region.sum())
    except Exception as e:
        print("ERR", it["id"], e, flush=True); vf = np.nan
    return dict(id=it["id"], datetime=it["datetime"], tile_cloud=it["cloud"], valid_frac=vf)

with ThreadPoolExecutor(12) as ex:
    rows = list(ex.map(valid_frac, items))
inv = pd.DataFrame(rows).sort_values("datetime")
if os.path.exists(inv_fn):   # keep previously scanned rows (incl. excluded items) in the inventory file
    old = pd.read_csv(inv_fn); inv = pd.concat([inv, old[~old.id.isin(inv.id)]]).sort_values("datetime")
inv.to_csv(inv_fn, index=False)
inv = inv[inv.id.isin([i["id"] for i in items])]
print(name, "scenes scanned:", len(inv), "with >=80% valid:", int((inv.valid_frac >= 0.8).sum()), flush=True)

inv["month"] = inv.datetime.str[:7]
byid = {i["id"]: i for i in items}

# Haze screen: SCL misses thin haze/smoke, which suppresses NDWI. For every candidate scene (>=80 % valid)
# compute the median B02 (blue) reflectance over valid region pixels; pick per month the candidate with the
# LOWEST median blue (least hazy). BLUE_MAX (default 1.0 = off) can reject hazy months; haze is
# handled instead by the core-water consistency test in a2_reservoir_area.py.
BLUE_MAX = float(os.environ.get("BLUE_MAX", "1.0"))
def blue_med(iid):
    v, _ = scl_valid(byid[iid], bounds); bl = reflectance(byid[iid], "blue", bounds)
    m = v & region & np.isfinite(bl)
    return float(np.median(bl[m])) if m.any() else np.nan
if "blue_med" not in inv.columns: inv["blue_med"] = np.nan
todo = inv[(inv.valid_frac >= 0.8) & inv.blue_med.isna()].id.tolist()
with ThreadPoolExecutor(8) as ex:
    for iid, bm in zip(todo, ex.map(blue_med, todo)):
        inv.loc[inv.id == iid, "blue_med"] = bm
full = pd.read_csv(inv_fn)
full = full.drop(columns=[c for c in ["blue_med"] if c in full.columns]).merge(inv[["id", "blue_med"]], on="id", how="left")
full.to_csv(inv_fn, index=False)
sel = []
for m, g in inv.groupby("month"):
    g = g[(g.valid_frac >= 0.8) & (g.blue_med <= BLUE_MAX)].sort_values(["blue_med", "valid_frac"], ascending=[True, False])
    if len(g):
        sel.append(g.iloc[0].id)
def process(iid):
    fn = os.path.join(outdir, iid + ".npz")
    if os.path.exists(fn):
        return
    it = byid[iid]
    v, scl = scl_valid(it, bounds)
    g = reflectance(it, "green", bounds); n = reflectance(it, "nir", bounds)
    s = reflectance(it, "swir16", bounds)   # 20 m -> 10 m nearest
    with np.errstate(invalid="ignore", divide="ignore"):
        ndwi = (g - n) / (g + n); mndwi = (g - s) / (g + s)
    valid = v & np.isfinite(ndwi) & np.isfinite(mndwi) & region
    pk = lambda a: np.packbits(a & valid)
    np.savez_compressed(fn, shape=np.array(valid.shape), valid=np.packbits(valid),
                        ndwi0=pk(ndwi > 0), ndwi01=pk(ndwi > 0.1), mndwi0=pk(mndwi > 0), mndwi01=pk(mndwi > 0.1),
                        scl_water=pk(scl == 6))
    print("saved", iid, flush=True)

with ThreadPoolExecutor(6) as ex:
    list(ex.map(process, sel))
json.dump(sel, open(os.path.join(outdir, "selected.json"), "w"))
for f in os.listdir(outdir):   # drop masks of scenes no longer selected
    if f.endswith(".npz") and f[:-4] not in sel: os.remove(os.path.join(outdir, f))
print(name, "months with valid scene:", len(sel))

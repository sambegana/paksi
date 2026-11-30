"""Shared helpers: AOI definitions, STAC search with caching, windowed COG reads."""
import os, json, math, time
import numpy as np

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(BASE, "data")
OUT = BASE
os.makedirs(DATA, exist_ok=True)

GDAL_ENV = dict(
    GDAL_DISABLE_READDIR_ON_OPEN="EMPTY_DIR",
    CPL_VSIL_CURL_ALLOWED_EXTENSIONS=".tif,.TIF",
    GDAL_HTTP_MULTIRANGE="YES",
    GDAL_HTTP_MERGE_CONSECUTIVE_RANGES="YES",
    GDAL_HTTP_MAX_RETRY="6",
    GDAL_HTTP_RETRY_DELAY="3",
    GDAL_HTTP_TIMEOUT="60",
    VSI_CACHE="FALSE",
    CURL_CA_BUNDLE="/root/.ccr/ca-bundle.crt",
)
for k, v in GDAL_ENV.items():
    os.environ.setdefault(k, v)

import rasterio
from rasterio.windows import from_bounds, Window
from rasterio.enums import Resampling
from pyproj import Transformer
from shapely.geometry import shape, box, mapping
from shapely.ops import transform as shp_transform

STAC = "https://earth-search.aws.element84.com/v1"
COLL = "sentinel-2-l2a"
START, END = "2019-01-01", "2026-11-27"

# OSM objects (Nominatim lookup, saved in data/osm/lookup.geojson)
OSM_IDS = {
    "duriangkang": "Waduk Duriangkang",      # relation 1640666
    "nongsa": "Waduk Nongsa",                # way 314064449
    "jatiluhur": "Waduk Jatiluhur",          # relation 6495627
}
EPSG = {"duriangkang": 32648, "nongsa": 32648, "jatiluhur": 32748,
        "nongsa_digital_park": 32648, "kabil": 32648, "bdx_jatiluhur": 32748}

# Site boxes (lon_min, lat_min, lon_max, lat_max) - see RINGKASAN.md for rationale
SITES = {
    # OSM way 1180363171 'Nongsa Digital Park' (1.1842-1.1880N, 104.0969-104.1030E) is only a
    # small part; the box covers the wider NDP campus + Waduk Nongsa surroundings.
    "nongsa_digital_park": dict(label="Nongsa Digital Park (Batam)",
                                bbox=(104.088, 1.172, 104.112, 1.196)),
    # OSM way 1471507717 'Kabil Integrated Industrial Estate' bbox 1.0942-1.1250N, 104.1267-104.1555E
    "kabil": dict(label="Kawasan Industri Kabil (Batam)",
                  bbox=(104.1267, 1.0942, 104.1555, 1.1250)),
    # Jl. Ir. H. Juanda (OSM, Nominatim) spans -6.5453..-6.5273N, 107.4159..107.4244E.
    # Exact BDx parcel unknown -> box around the road, ~3-5 km E/SE of the dam.
    "bdx_jatiluhur": dict(label="Koridor Jl. Ir. H. Juanda, Jatiluhur (Purwakarta)",
                          bbox=(107.405, -6.552, 107.435, -6.520)),
}

def load_osm():
    d = json.load(open(os.path.join(DATA, "osm", "lookup.geojson")))
    out = {}
    for f in d["features"]:
        out[f["properties"].get("display_name", "").split(",")[0]] = shape(f["geometry"])
    return out

def to_utm(geom, epsg):
    tr = Transformer.from_crs(4326, epsg, always_xy=True)
    return shp_transform(lambda x, y, z=None: tr.transform(x, y), geom)

def bbox_to_utm(bbox, epsg, snap=20):
    tr = Transformer.from_crs(4326, epsg, always_xy=True)
    xs, ys = [], []
    for x in (bbox[0], bbox[2]):
        for y in (bbox[1], bbox[3]):
            a, b = tr.transform(x, y); xs.append(a); ys.append(b)
    return snap_bounds((min(xs), min(ys), max(xs), max(ys)), snap)

def snap_bounds(b, snap=20):
    return (math.floor(b[0] / snap) * snap, math.floor(b[1] / snap) * snap,
            math.ceil(b[2] / snap) * snap, math.ceil(b[3] / snap) * snap)

def utm_bounds_to_lonlat(b, epsg):
    tr = Transformer.from_crs(epsg, 4326, always_xy=True)
    x0, y0 = tr.transform(b[0], b[1]); x1, y1 = tr.transform(b[2], b[3])
    return (x0, y0, x1, y1)

# ---------------- STAC ----------------
def search_items(name, bbox_ll, start=START, end=END, refresh=False):
    """Return list of compact item dicts; cached in data/stac_<name>.json"""
    fn = os.path.join(DATA, f"stac_{name}.json")
    if os.path.exists(fn) and not refresh:
        return json.load(open(fn))
    from pystac_client import Client
    c = Client.open(STAC)
    res = []
    s = c.search(collections=[COLL], bbox=list(bbox_ll), datetime=f"{start}/{end}", limit=200)
    for it in s.items():
        p = it.properties
        d = dict(id=it.id, datetime=p["datetime"], cloud=p.get("eo:cloud_cover"),
                 epsg=p.get("proj:epsg") or p.get("proj:code"), baseline=p.get("s2:processing_baseline"),
                 mgrs=p.get("grid:code") or it.id.split("_")[1], assets={},
                 boa_offset_applied=p.get("earthsearch:boa_offset_applied"))
        for k in ["blue", "green", "red", "nir", "swir16", "scl"]:
            a = it.assets[k]
            rb = (a.extra_fields.get("raster:bands") or [{}])[0]
            d["assets"][k] = dict(href=a.href, scale=rb.get("scale", 1.0 if k == "scl" else 1e-4),
                                  offset=rb.get("offset", 0.0))
        res.append(d)
    # de-duplicate reprocessed items: same tile+date -> keep highest processing suffix
    best = {}
    for d in res:
        tile_date = "_".join(d["id"].split("_")[:3])
        sfx = int(d["id"].split("_")[3])
        if tile_date not in best or sfx > best[tile_date][0]:
            best[tile_date] = (sfx, d)
    res = sorted([v[1] for v in best.values()], key=lambda d: d["datetime"])
    json.dump(res, open(fn, "w"))
    return res

# ---------------- reading ----------------
def read_window(href, bounds, res=10, resampling=Resampling.nearest, retries=3):
    """Read `bounds` (UTM, same CRS as file) at `res` m from a COG; outside-of-file = 0."""
    W = int(round((bounds[2] - bounds[0]) / res)); H = int(round((bounds[3] - bounds[1]) / res))
    out = None
    for attempt in range(retries):
        try:
            with rasterio.Env(**GDAL_ENV):
                with rasterio.open(href) as src:
                    out = np.zeros((H, W), dtype=src.dtypes[0])
                    fb = src.bounds
                    ib = (max(bounds[0], fb.left), max(bounds[1], fb.bottom),
                          min(bounds[2], fb.right), min(bounds[3], fb.top))
                    if ib[0] >= ib[2] or ib[1] >= ib[3]:
                        return out
                    win = from_bounds(*ib, transform=src.transform)
                    w = int(round((ib[2] - ib[0]) / res)); h = int(round((ib[3] - ib[1]) / res))
                    arr = src.read(1, window=win, out_shape=(h, w), resampling=resampling)
                    c0 = int(round((ib[0] - bounds[0]) / res)); r0 = int(round((bounds[3] - ib[3]) / res))
                    out[r0:r0 + h, c0:c0 + w] = arr
                    return out
        except Exception as e:
            if attempt == retries - 1:
                raise
            time.sleep(3 * (attempt + 1))
    return out

def reflectance(item, key, bounds, res=10, resampling=Resampling.nearest):
    a = item["assets"][key]
    dn = read_window(a["href"], bounds, res, resampling)
    # Earth Search v1 items with earthsearch:boa_offset_applied=True already have the -1000 DN
    # BOA_ADD_OFFSET removed (verified: open-water green DN ~300-900, not ~1300-1900), even though
    # raster:bands still lists offset -0.1. Apply the offset only when it has NOT been applied.
    off = 0.0 if item.get("boa_offset_applied", True) else a["offset"]
    r = dn.astype("float32") * a["scale"] + off
    r[dn == 0] = np.nan
    return r

INVALID_SCL = (0, 1, 3, 8, 9, 10)   # nodata, saturated, cloud shadow, cloud med/high, cirrus

def scl_valid(item, bounds, res=10):
    s = read_window(item["assets"]["scl"]["href"], bounds, res, Resampling.nearest)
    return ~np.isin(s, INVALID_SCL), s

def rasterize_geom(geom_utm, bounds, res=10):
    from rasterio.features import rasterize
    from rasterio.transform import from_origin
    W = int(round((bounds[2] - bounds[0]) / res)); H = int(round((bounds[3] - bounds[1]) / res))
    tf = from_origin(bounds[0], bounds[3], res, res)
    return rasterize([(mapping(geom_utm), 1)], out_shape=(H, W), transform=tf, fill=0, dtype="uint8").astype(bool)

def offset_unambiguous(item):
    """Exclude items with processing baseline >= 04.00 whose earthsearch:boa_offset_applied flag is False:
    spot checks showed some of them already offset-corrected and others not, so their reflectance
    scale is ambiguous (~3% of items)."""
    b = item.get("baseline") or "00"
    return not (b >= "04" and not item.get("boa_offset_applied"))

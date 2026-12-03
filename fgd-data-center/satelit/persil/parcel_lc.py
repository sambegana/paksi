import re, sys, json, numpy as np, rasterio
from rasterio.windows import from_bounds
from rasterio.features import rasterize
from shapely.geometry import Polygon, mapping
from pyproj import Geod
geod=Geod(ellps="WGS84")
ENV=dict(GDAL_DISABLE_READDIR_ON_OPEN="EMPTY_DIR", CPL_VSIL_CURL_ALLOWED_EXTENSIONS=".tif", GDAL_HTTP_MAX_RETRY="3")
def pts_from(txt, lonpat, latpat):
    p=[(float(a),float(b)) for a,b in re.findall(r'^\s*\d+\s+('+lonpat+r')\s+('+latpat+r')',open(txt).read(),re.M)]
    return p
sites={}
s=pts_from(sys.argv[1], r'104\.\d+', r'0\.\d+'); sites['setokok']=(Polygon(s), 'N00E102', '10N_100E')
b=pts_from(sys.argv[2], r'107\.\d+', r'-6\.\d+')[:21]; sites['bdx']=(Polygon(b), 'S09E105', '00N_100E')
WC="https://esa-worldcover.s3.eu-central-1.amazonaws.com/v200/2021/map/ESA_WorldCover_10m_2021_v200_{}_Map.tif"
WC20="https://esa-worldcover.s3.eu-central-1.amazonaws.com/v100/2020/map/ESA_WorldCover_10m_2020_v100_{}_Map.tif"
HAN="https://storage.googleapis.com/earthenginepartners-hansen/GFC-2024-v1.12/Hansen_GFC-2024-v1.12_{}_{}.tif"
names={10:'pohon',20:'semak',30:'rumput',40:'pertanian/sawah',50:'terbangun',60:'lahan terbuka',80:'air',90:'lahan basah herba',95:'mangrove',100:'lumut'}
def read(url, poly):
    with rasterio.Env(**ENV):
        with rasterio.open(url) as src:
            bb=poly.bounds
            w=from_bounds(*bb, transform=src.transform).round_offsets().round_lengths()
            from rasterio.windows import Window
            w=Window(w.col_off-1,w.row_off-1,w.width+3,w.height+3)
            a=src.read(1,window=w); t=src.window_transform(w)
    m=rasterize([(mapping(poly),1)],out_shape=a.shape,transform=t,fill=0,dtype='uint8').astype(bool)
    H,W=a.shape; resx,resy=t.a,-t.e; ar=np.zeros(H)
    for r in range(H):
        lt=t.f-r*resy; x0=t.c
        A,_=geod.polygon_area_perimeter([x0,x0+resx,x0+resx,x0],[lt,lt,lt-resy,lt-resy]); ar[r]=abs(A)/1e4
    return a,m,np.repeat(ar[:,None],W,axis=1)
out={}
for k,(poly,wct,ht) in sites.items():
    A,_=geod.geometry_area_perimeter(poly); r={'poly_area_ha':round(abs(A)/1e4,2)}
    for lab,url in [('worldcover2021',WC.format(wct)),('worldcover2020',WC20.format(wct))]:
        try:
            a,m,ar=read(url,poly)
            r[lab]={names.get(int(c),str(c)):round(float(ar[m&(a==c)].sum()),2) for c in np.unique(a[m])}
        except Exception as e: r[lab]='ERR '+str(e)[:120]
    try:
        ly,m,ar=read(HAN.format('lossyear',ht),poly); tc,_,_=read(HAN.format('treecover2000',ht),poly)
        f=m&(tc>=30)
        r['hansen_tc2000_ge30_ha']=round(float(ar[f].sum()),2)
        r['hansen_loss_2001_2024_ha']=round(float(ar[f&(ly>0)].sum()),2)
        r['hansen_loss_by_year']={2000+int(y):round(float(ar[f&(ly==y)].sum()),2) for y in np.unique(ly[f]) if y>0}
    except Exception as e: r['hansen']='ERR '+str(e)[:150]
    out[k]=r
print(json.dumps(out,indent=1,ensure_ascii=False))

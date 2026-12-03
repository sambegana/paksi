import json,sys,re
from shapely.geometry import shape, Polygon
from pyproj import Transformer
from shapely.ops import transform
g=json.load(open(sys.argv[1]))
txt=open(sys.argv[2]).read()
pts=[(float(a),float(b)) for a,b in re.findall(r'^\s*\d+\s+(107\.\d+)\s+(-6\.\d+)',txt,re.M)]
pts=pts[:21]
site=Polygon(pts)
tr=Transformer.from_crs(4326,32748,always_xy=True).transform
s=transform(tr,site); print('site area ha',round(s.area/1e4,2),'centroid',site.centroid)
for f in g['features']:
    geom=transform(tr,shape(f['geometry']))
    print(f['properties'].get('name'),f['properties'].get('osm_type'),f['properties'].get('osm_id'),'area ha',round(geom.area/1e4,1),'min dist m',round(s.distance(geom),0), 'centroid dist m', round(s.centroid.distance(geom),0))

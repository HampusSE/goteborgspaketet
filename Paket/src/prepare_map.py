# Offline preparation from Natural Earth admin-1 v5.1.1 at 1:10m.
import shapefile,shapely,json,pyproj,sys
from shapely.ops import transform
from shapely.geometry import shape
from pathlib import Path
src=shapefile.Reader(sys.argv[1])
project=pyproj.Transformer.from_crs(4326,3006,always_xy=True).transform
def local(x,y):return round((x-550000)*1e-6,6),round((y-6900000)*1e-6,6)
result={}
for row in src.iterShapeRecords(fields=['adm0_a3','iso_3166_2','name']):
    if row.record.adm0_a3!='SWE':continue
    code=row.record.iso_3166_2
    region=transform(project,shape(row.shape.__geo_interface__)).buffer(0)
    result[code]=[]
    for poly in shapely.get_parts(region):
        if poly.area<20e6:continue
        poly=poly.simplify(1350,preserve_topology=True)
        poly=shapely.geometry.polygon.orient(poly,sign=1)
        result[code].append([local(*p) for p in list(poly.exterior.coords)[:-1]])
assert len(result)==21
Path(__file__).with_name('lan.json').write_text(json.dumps(result,separators=(',',':')))
print(local(*project(11.97,57.707)))

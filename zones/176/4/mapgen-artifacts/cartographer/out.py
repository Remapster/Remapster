import json,subprocess,re
from shapely.geometry import Polygon
o=json.loads(subprocess.run(['./mgpy','measure.py','outline','450','560','1760','1520','--climb','60','--tol','0.15','--min-area','25','--json'],capture_output=True,text=True).stdout)
for f in o['floors']:
    print(f['box'],f['area_yalm2'],[(r['kind'],len(r['runs'])) for r in f['rings']])

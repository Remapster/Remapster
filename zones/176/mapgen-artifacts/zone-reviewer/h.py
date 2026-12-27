import json,sys
from PIL import Image
import numpy as np
for m,n,pts in [(1,'caves',[(400,720),(420,720),(385,755),(400,765),(400,660),(390,645),(1060,930),(1015,930),(1040,930)]),(3,'cave',[(470,1295),(470,1320),(500,1275),(390,1290),(405,1290)]),(2,'cave',[(885,890),(910,890),(930,890)])]:
    im=Image.open(f'maps/{m}/heightmap.{n}.webp'); a=np.asarray(im); j=json.load(open(f'maps/{m}/heightmap.{n}.json'))
    print(m,a.shape,{k:v for k,v in j['range'].items()},[ (p,a[p[1],p[0]].tolist()) for p in pts])

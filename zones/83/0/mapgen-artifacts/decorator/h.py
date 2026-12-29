import json,re
from PIL import Image
j=json.load(open('heightmap.field.json'));print({k:v for k,v in j.items() if len(str(v))<300})

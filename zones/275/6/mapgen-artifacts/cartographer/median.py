import json
from PIL import Image, ImageDraw
import re
j=json.load(open('heightmap.halls.json')); print({k:(v if len(str(v))<200 else type(v).__name__) for k,v in j.items()})

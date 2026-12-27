import json
from PIL import Image
import numpy as np
def load(t):
    j=json.load(open(f'heightmap.{t}.json'));print(t,{k:v for k,v in j.items() if k not in('notfloor','coverage','cover')} if t=='halls' else '')
    return j
load('halls')

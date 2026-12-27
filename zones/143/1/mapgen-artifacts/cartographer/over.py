import numpy as np,heapq
from PIL import Image
im=np.array(Image.open('heightmap.mine.webp').convert('RGBA'))
import subprocess,json
def grid(b):
    r=json.loads(subprocess.run(['./mgpy','measure.py','grid',*map(str,b),'--step','0.5','--json'],capture_output=True,text=True).stdout)
    return r
r=grid((960,1048,984,1064)); print(str(r)[:400])

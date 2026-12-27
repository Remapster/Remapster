import numpy,PIL;print(numpy.__version__)
from PIL import Image
im=Image.open('heightmap.ground.webp');print(im.size,im.mode)
for m in('scipy','skimage','shapely','cv2'):
    try: __import__(m);print(m)
    except Exception as e: print(e)

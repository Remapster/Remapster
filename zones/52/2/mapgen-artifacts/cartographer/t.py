import importlib
for m in('numpy','PIL','scipy','cv2','shapely','skimage'):
    try: importlib.import_module(m);print(m,'ok')
    except Exception as e: print(m,e)
import json;print(open('gamemap.json').read())

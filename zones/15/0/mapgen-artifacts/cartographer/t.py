import importlib
for m in "numpy PIL scipy shapely cv2 skimage".split():
    try: importlib.import_module(m); print(m,"ok")
    except Exception as e: print(m,e)

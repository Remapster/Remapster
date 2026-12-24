import sys
for m in ('numpy','PIL','scipy','skimage','shapely','cv2'):
    try: __import__(m); print(m,'ok')
    except Exception as e: print(m,e)

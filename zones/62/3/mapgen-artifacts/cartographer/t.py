for m in ('numpy','PIL','cv2','scipy','shapely','skimage'):
    try: __import__(m); print(m,'ok')
    except Exception as e: print(m,e)

import sys
for m in ("numpy","PIL","shapely","scipy","cv2","skimage"):
    try:
        __import__(m); print(m,"ok")
    except Exception as e: print(m,e)

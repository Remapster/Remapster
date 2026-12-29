import sys;print(sys.version)
try:
  import shapely;print(shapely.__version__)
except Exception as e: print(e)

import sys
for m in ('shapely','numpy','PIL','scipy'):
    try: __import__(m); print(m,'ok')
    except Exception as e: print(m,e)

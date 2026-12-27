exec(open('scratch/build.py').read())
print(len(ring),Polygon(ring).is_valid); print(ring)
for k in [(1075,1030),(1070,1033),(1068,1035)]: print(k, Polygon(ring).exterior.distance(Point(k)))
i=smooth(isl[7] if isl[7].area>4000 else max(isl,key=lambda a:a.area)); print(rnd(i.exterior.coords))

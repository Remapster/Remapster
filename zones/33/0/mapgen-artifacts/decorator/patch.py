t=open('scratch/build.py').read()
a=t.index("m=((g-r)<14)"); b=t.index("def ring(mask)")
t=t[:a]+t[b:]
a=t.index("cap=ring(m)"); b=t.index("def pts(c)")
t=t[:a]+'''teal=nd.gaussian_filter((g-r).astype(float),2)
rad=[]
for k in range(360):
    a=math.radians(k); rr=np.arange(215,300,.5)
    v=nd.map_coordinates(teal,[C[1]-64+rr*math.sin(a),C[0]-64+rr*math.cos(a)],order=1)
    # outermost radius still on the plate: ends a run of 6 px of teal
    tl=v>24
    i=next((i for i in range(len(rr)-12) if tl[i:i+12].all()),None)
    rad.append(rr[i] if i is not None else np.nan)
rad=np.array(rad); rad[86:95]=np.nan
ok=~np.isnan(rad); rad=np.interp(range(360),np.flatnonzero(ok),rad[ok],period=360)
rad=nd.median_filter(rad,5,mode='wrap')
print(rad[::5].round())
cap=Polygon([(C[0]+q*math.cos(math.radians(k)),C[1]+q*math.sin(math.radians(k))) for k,q in enumerate(rad)]).simplify(2)
print('cap',cap.bounds,len(cap.exterior.coords))
'''+t[b:a]+t[b:].split("def pts(c)",1)[0].replace(t[b:a],'').join(['',''])+t[t.index("def pts(c)"):]
a=t.index("add('inner-sea','<path id=\"water.sea\""); b=t.index("# capital")
t=t[:a]+'''add('inner-sea','<path id="water.sea" data-layer="water" class="rm-f-water" d="M%s Z"/>'%pts(cap.exterior.coords[:-1]))
tint=sea.buffer(-1,join_style=2).difference(cap).difference(built.buffer(1,join_style=2)).difference(box(1019,1300,1029,1445))
add('inner-sea','<path id="water.shallows" data-layer="decorations" class="rm-f-water" fill-rule="evenodd" d="%s"/>'%dd(tint))
'''+t[b:]
a=t.index("h=math.degrees(math.asin"); b=t.index("add('causeway','<path id=\"causeway.road\"")
t=t[:a]+'''h=math.degrees(math.asin(W/R1))
    arc=[(C[0]+R1*math.cos(math.radians(z)),C[1]+R1*math.sin(math.radians(z))) for z in np.linspace(a+h,a+72-h,17)]
    add('inner-sea','<path id="capital.ring-%d" data-layer="landmarks" class="rm-s-building" d="M%s"/>'%(k+1,pts(arc)))
'''+t[b:]
t=t.replace('id="shelf-%d" data-layer="water"','id="shelf-%d" data-layer="decorations"')
open('scratch/build.py','w').write(t)

s=open('scratch/build.py').read()
a=s.index("out.append(f'<g id=\"spire"); b=s.index("h=open('drawing.svg')")
s=s[:a]+'''k=ctx.index((817,1122)); m=ctx.index((783,1122))
sp=ctx[k:m+1]; neck=ctx[:k+1]+ctx[m:]
out.append(f\'\'\'<g id="spire-of-vahzl" data-name="Spire of Vahzl">
<path id="floor-6" class="rm-f-floor_field" data-layer="context" d="{d(neck)}"/>
<path id="floor-7" class="rm-f-floor_field" data-layer="floor-L0" d="{d(sp)}"/>
<path id="wall-{n}" class="rm-s-wall" data-layer="walls" data-unreached="1" d="{d(sp,False)}"/>
</g>\'\'\')
'''+s[b:]
open('scratch/build2.py','w').write(s)

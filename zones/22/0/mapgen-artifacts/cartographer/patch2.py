s=open('scratch/build2.py').read()
a=s.index("k=ctx.index("); b=s.index("h=open('drawing.svg')")
s=s[:a]+'''sp=ctx[1:]+ctx[:1]
out.append(f\'\'\'<g id="spire-of-vahzl" data-name="Spire of Vahzl">
<path id="floor-6" class="rm-f-floor_field" data-layer="floor-L0" d="{d(sp)}"/>
<path id="wall-{n}" class="rm-s-wall" data-layer="walls" data-unreached="1" d="{d(sp,False)}"/>
</g>\'\'\')
'''+s[b:]
for x,y in (("L598,826'","L598,825'"),("L598,838 L598,832'","L598,838 L598,833'"),("L624,838'","L623,838'"),("'M630,838","'M631,838")):
    assert x in s; s=s.replace(x,y)
open('scratch/build.py','w').write(s)

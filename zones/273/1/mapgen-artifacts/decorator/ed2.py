s=open('scratch/build.py').read()
for a,b in [("634,927,180","636,926,166"),("571,996,90","573,995,-8"),("698,993,90","698,992,180"),("633,1058,180","633,1057,194"),
 ('class="rm-f-pond" data-layer="water"','class="rm-f-pond" data-layer="landmarks"'),('class="rm-s-water_edge" data-layer="water"','class="rm-s-water_edge" data-layer="landmarks"')]:
    assert a in s,a; s=s.replace(a,b)
open('scratch/build.py','w').write(s)

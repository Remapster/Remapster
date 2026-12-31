p='out/decor.svg'; s=open(p).read()
a='<g id="north-caves" data-name="North Caves">\n'
assert s.count(a)==1
s=s.replace(a,a+'<path id="water.pond-north-west" class="rm-f-pond" data-layer="water" d="M566,613 L566,621 L562,630 L549,630 L545,621 L543,613 L544,608 L548,605 L557,607Z"/>\n')
b='<g id="south-caves" data-name="South Caves">\n'
assert s.count(b)==1
s=s.replace(b,'<g id="round-chamber" data-name="Round Chamber">\n<path id="machine" class="rm-f-paper rm-s-building" data-layer="landmarks" d="M608,470 L613,473 L614,477 L612,480 L617,482 L616,485 L611,484 L610,486 L606,486 L605,484 L600,485 L599,482 L604,480 L602,477 L603,473Z"/>\n</g>\n'+b)
open(p,'w').write(s)

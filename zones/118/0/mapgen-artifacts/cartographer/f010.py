p='out/drawing.svg'; s=open(p).read()
for a,b in [('d="M755,734 L753,741','d="M760,731 L755,734 L753,741'),
 ('d="M762,735 L757,726','d="M760,731 L757,726'),
 ('L757,726 L762,735 L770,731','L757,726 L760,731 L770,731'),
 ('L761,727 L759,731 L755,734','L761,727 L760,731 L755,734')]:
    assert s.count(a)==1,(a,s.count(a)); s=s.replace(a,b)
open(p,'w').write(s)

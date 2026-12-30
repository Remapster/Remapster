p='out/drawing.svg'; s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,(a,s.count(a)); s=s.replace(a,b)
r('<path id="ledge-122" class="rm-s-wall" data-layer="walls" d="M787,1521 L797,1520"/>\n','')
r('d="M808,1519 L820,1521 L838,1520 L848,1521"','d="M787,1521 L797,1520 L803,1520 L808,1519 L812,1518 L817,1520 L820,1521 L838,1520 L848,1521"')
r('<path id="ledge-106"','<path id="ledge-152" class="rm-s-wall" data-layer="walls" d="M627,909 L636,911 L643,911 L649,913"/>\n<path id="ledge-106"')
r('L607,766 L577,766"','L607,766 L577,766 L578,738"')
r('L607,771 L577,771"','L607,771 L577,771 L571,773 L567,765 L568,738"')
r('L607,1117 L577,1117"','L607,1117 L577,1117 L571,1114 L567,1124 L567,1150"')
r('L607,1122 L577,1122"','L607,1122 L577,1122 L577,1150"')
open(p,'w').write(s)

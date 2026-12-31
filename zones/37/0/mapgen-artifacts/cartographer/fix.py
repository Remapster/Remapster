s=open("scratch/draw.py").read()
for a,b in (('"ledge-west"','"ledge-1"'),('"ledge-north"','"ledge-2"'),('"wall-t95f35"','"wall-1"'),
 ('id="pit-{a}"','id="wall-{2+d//320*3}"'),('f"rail-{a}-1"','f"wall-{3+d//320*3}"'),('f"rail-{a}-2"','f"wall-{4+d//320*3}"')):
    assert a in s; s=s.replace(a,b)
s=s.replace('src[:src.index("</defs>")+7]','src[:src.index("</defs>")+7]')
open("scratch/draw.py","w").write(s)

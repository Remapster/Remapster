p='scratch/fin.py'; s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,a; s=s.replace(a,b)
r("from the north by (969, 947), (976, 957) and (980, 979)","from the north by (949, 919), (946, 935), (952, 944), (964, 944), (976, 957) and (980, 979)")
r("from about (961, 942) to ledge-6","from about (949, 918) by those points to ledge-6")
r('"box":[972,944,1034,1012]','"box":[944,916,1034,1012]')
r("of the 12 that lint prints in its short list, all are the coast at the map's edge, open ends of ledges, or the open north end of the east basin. I did not open the other 6.","the coast at the map's edge, open ends of ledges, and the open north end of the east basin.")
open(p,'w').write(s)

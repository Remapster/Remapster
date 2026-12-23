import re
p='out/decor.svg'; s=open(p).read()
# the coast as a decoration line; the sea reaches under the coast wall's own stroke
s=re.sub(r'(<path id=")water\.(coast-\d" data-layer=")water(" class="rm-s-)water_edge',r'\1\2decorations\3decoration',s)
open(p,'w').write(s)
q='scratch/labels.py'; t=open(q).read()
for a,b in (
 ("put('z334',1072,1680,14,34","put('z334',1064,1676,14,34"),("(1048,1586)","(1039,1584)"),
 ("1248,402,72,40","1248,396,76,36"),
 ("put('z33a',963,1405,20,22","put('z33a',963,1405,20,16"),
 ("put('z33c',1175,775,26,34","put('z33c',1162,771,26,26"),
 ("put('z33g',992,771,18,196","put('z33g',980,752,18,214"),
 ("put('z338',1497,914,20,34","put('z338',1500,898,55,34"),
 ("over the sea, with a leader'","over the sea, with a leader; anchor moved to the side of the tower',(1250,1036)"),
 ("'type':'sea'","'type':'water_name','style':'label.sea'")):
    assert a in t,a; t=t.replace(a,b)
open(q,'w').write(t)

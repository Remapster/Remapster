import re
p='out/decor.svg'; s=open(p).read()
W='<polygon id="water.shrine" class="rm-f-pond" data-layer="water" points="983,630 975,617 973,602 973,514 975,501 980,489 988,478 998,470 1011,465 1024,463 1037,465 1050,470 1060,478 1068,489 1073,501 1075,514 1075,602 1073,617 1065,630 1050,616 1045,605 1045,566 1052,554 1052,536 1056,526 1058,514 1056,502 1051,493 1043,486 1034,482 1024,480 1014,482 1005,486 997,493 992,502 990,514 992,526 996,536 996,554 1003,566 1003,605 998,616"/>'
def flight(i,lines):
    return '<g id="%s" data-layer="stairs">\n%s\n</g>'%(i,'\n'.join('<polyline class="rm-s-stair" data-layer="stairs" points="%s"/>'%' '.join('%d,%d'%q for q in l) for l in lines))
st=lambda i,a,b,ys: flight(i,[[(a,y),(b,y)] for y in ys])
sh=[W,st('stairs.dais',1018,1030,[536,541,546]),
 flight('stairs.shrine',[[(x,y),(1013,y+4),(1035,y+4),(2048-x,y)] for x,y in [(1004,605),(1002,609),(1000,613),(998,617)]])]
ha=[st('stairs.long',1016,1032,range(664,765,5)),
 flight('stairs.north-gate',[[(a,y),(2048-a,y)] for a,y in [(1006,866),(1008,871),(1010,876)]]),
 flight('stairs.south-gate',[[(a,y),(2048-a,y)] for a,y in [(1010,1108),(1008,1113),(1006,1118)]])]
for n,ys in (('north',[955,959,963,967]),('south',[1017,1021,1025,1029])):
    ha.append(st('stairs.statue-%s-west'%n,1005,1016,ys)); ha.append(st('stairs.statue-%s-east'%n,1032,1043,ys))
for k,y in enumerate((1239,1266,1367,1394,1495,1522),1): ha.append(st('stairs.hall-%d'%k,1014,1034,range(y,y+16,5)))
L='<polygon id="statue.%s" class="rm-f-paper rm-s-building" data-layer="landmarks" points="%s"/>'
ha+=[L%('north','1017,953 1031,953 1031,966 1029,971 1024,974 1019,971 1017,966'),L%('south','1017,1031 1031,1031 1031,1018 1029,1013 1024,1010 1019,1013 1017,1018')]
for g,c in (('hall',ha),('shrine',sh)):
    s=re.sub(r'(<g id="%s" data-name="[^"]*">\n).*?(</g>\n(?=<g id="[a-z-]+" data-name|</svg>))'%g,lambda m:m[1]+'\n'.join(c)+'\n'+m[2],s,flags=re.S)
open(p,'w').write(s)

s=open('scratch/build.py').read()
import re
new={
'bank.north-west.w':'(682,712),(685,690),(680,664),(668,636),(652,608),(634,582),(616,552)',
'bank.north-west.e':'(716,709),(717,690),(710,664),(705,636),(700,610),(686,588),(664,556),(640,526)',
'bank.north.w':'(984,594),(1000,582),(1008,560),(1022,538),(1036,520),(1045,502),(1050,484)',
'bank.north.e':'(944,613),(958,624),(982,624),(1002,610),(1020,594),(1030,568),(1050,548),(1068,526),(1078,506),(1082,486)',
'bank.north-east.w':'(1112,658),(1136,646),(1166,642),(1180,628),(1186,608),(1204,592),(1220,568),(1232,540)',
'bank.north-east.e':'(1116,693),(1148,686),(1178,680),(1198,666),(1208,642),(1218,620),(1236,602),(1248,578),(1258,552)',
'bank.west.w':'(458,1032),(454,1008),(440,986),(422,966),(406,946),(392,926)',
'bank.west.e':'(494,1064),(484,1044),(482,1018),(478,994),(464,972),(454,956),(440,934),(424,908)',
'bank.east.e':'(1486,1184),(1494,1191),(1512,1196),(1534,1200)',
'bank.east.w':'(1418,1120),(1432,1132),(1438,1152),(1434,1176),(1438,1200),(1452,1220),(1476,1236),(1500,1248),(1520,1254)',
}
for k,v in new.items():
    s,n=re.subn(rf"('{re.escape(k)}':\('[^']+',\[).*?(\]\))",lambda m:m[1]+v+m[2],s); assert n==1,k
# straight water ends: edges of the water only, never drawn
s=s.replace("lines+=[LineString(box(","""for n in ('north-west','north','north-east','west','east'):
    lines.append(LineString([B[f'bank.{n}.w'][1][-1],B[f'bank.{n}.e'][1][-1]]))
lines+=[LineString(box(""",1)
s=s.replace('data-tree="canopy"','data-tree="tree-adoulin"')
s=s.replace("s=open('decor.svg').read()","exec(open('scratch/band.py').read())\ns=open('decor.svg').read()",1)
open('scratch/build.py','w').write(s)

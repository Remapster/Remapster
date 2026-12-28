import json,re
boxes=[([271.5,258,281,277.2],[0,16.5]),([286,296,302,303],[0,16.5]),([258.2,343.2,264.5,357.5],[-8,15.4]),([202.8,170.5,221.5,177.2],[5,18.5]),([221.8,194,229.5,201.2],[4,14])]
sel=[{"source":"main","box":b,"h":h} for b,h in boxes]
names=sorted({l.split('|')[1].strip() for l in open('scratch/meshes.txt') if l.count('|')>=8 and l[0].isdigit()})
plants=[n for n in names if re.match(r'_goz_hayashi|_go_ytr|_go_ckk|_goz_ku|_go_yk|_goz_up|_goz_ll',n)]
under=[n for n in names if re.match(r'_(bk|ba|ka1|tu|fr|fl|dan|ana)_?\w*$',n) and n not in plants]
print(under)
P=[{"op":"drop","names":plants,"why":"trees and bushes over the ground"},{"op":"drop","names":under,"why":"undergrowth that covers each piece of ground"}]
t={"format":"remapster-trim/2","trims":[
 {"name":"ground","why":"the open ground of the island and the mainland","target":[{"source":"main"}],"exclude":sel,"ops":P},
 {"name":"tunnels","why":"the tunnels that run under the high ground to the exits","target":sel,"ops":P+[{"op":"cut","above":3,"why":"the high ground and the tunnel roofs over them"}]}]}
json.dump(t,open('out/trim.json','w'),indent=1)

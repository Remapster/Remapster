import json
s=open('scratch/draw_r1.py').read()
def r(a,b):
    global s
    assert s.count(a)==1,(a,s.count(a)); s=s.replace(a,b)
r("1120,917 1126,916 1127,908 1126,900","1120,917 1127,917")
r("- 1134,911 1135,905","- 1127,917 1132,914 1135,905")
r("- 1051,1103 1041,1107","- 1060,1096 1058,1102 1046,1107 1041,1107")
r("989,1171 971,1171 962,1172 948,1175","989,1171 972,1171 968,1163")
r("- 962,1163 961,1155 958,1148","- 968,1163 958,1148")
r("- 962,1122 950,1118","- 968,1119 962,1122 950,1118")
r("992,1113 990,1117","992,1113 982,1125 968,1119")
a=s.index("- 948,1112 953,1108");b=s.index('"""',a);s=s[:a]+s[b:]
r("\nn=itertools.count(1)\n","\nn=itertools.count(1);rings=[[],[]];k0=0\n")
r("    last=p[-1]\n","    last=p[-1]\n    if p[0]=='968,1119':k0=1\n    for q in p:\n        if not rings[k0] or rings[k0][-1]!=q:rings[k0].append(q)\n")
r("g=['<g id","isl=rings[1][:-1][::-1]\nF=' '.join(rings[0])\ng=['<g id")
r("fl('floor-L0',F)]","fl('floor-L0',F).replace(' Z\"',' Z M'+' L'.join(isl)+' Z\"')]")
open('scratch/draw.py','w').write(s)
D,R="decorator","reviewer"
h=json.load(open('out/handoff.json'))
h=[e for e in h if e['id'] in('four-openings','gates','trunks-and-rocks')]
for e in h:e['text']=e['text'].replace('Bulges of the ledges','Bulges of the wall')
h+=[dict(id="hilltops-left-out",**{"for":[D,R]},text="Since r2 the hilltops are bare paper and each bank is one closed wall at its foot, as F004 and F005 ask and as the other maps of the zone are drawn. This is a known difference from the surveyor's handoffs hilltops, ways-up and passages: in the data people can walk up at four places, near 987,1121, 1056,1099, 1130,913 and 966,1167. None was tested in the game. If one proves open there, these gaps and the hilltop floor have to come back, on all maps of the zone alike. Draw no arrows or stairs at them."),
dict(id="walls-only-from-data",**{"for":[D,R]},text="The game map shows only a round wood of tree crowns and does not line up. All shapes here come from the data.")]
for i,((x,y),to) in enumerate([((931,1188),0),((852,1261),1),((852,1231),1),((866,1020),2),((909,1020),2),((982,1020),2),((1026,1020),2),((1032,1020),2),((1041,1020),2),((1043,872),2),((1044,936),2),((1051,892),2),((1101,892),2),((1160,892),2),((1248,956),4),((1300,933),4),((893,1276),5),((948,1212),5),((1012,1212),5),((1037,1212),5)]):
    h.append(dict(id="hilltop-way-%d"%(i+1),**{"for":[D,R]},meant=True,text="The brief's way to 264/%d here lies on a hilltop 8 to 10 yalm up, which is left out (hilltops-left-out): no floor, no opening and no stairs."%to,applies_to={"box":[x-4,y-4,x+4,y+4]}))
json.dump(h,open('out/handoff.json','w'),indent=1)

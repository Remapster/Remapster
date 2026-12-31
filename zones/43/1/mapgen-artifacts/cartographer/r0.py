import re,json
p='out/drawing.svg'; t=open(p).read()
def r(a,b):
    global t
    assert t.count(a)==1,(a,t.count(a)); t=t.replace(a,b)
r('L1261,1377 L1259,1381 L1248,1383 L1241,1380','L1261,1377 L1259,1382 L1241,1382')
r('L1119,1453 L1113,1450 L1111,1445 L1115,1434 L1133,1434','L1119,1453 L1112,1450 L1112,1434 L1133,1434')
r('d="M1258,1381 L1259,1381 L1261,1377','d="M1259,1382 L1261,1377')
r('L1133,1434 L1115,1434 L1114,1435"','L1133,1434 L1112,1434"')
r('d="M1111,1445 L1113,1450 L1119,1453','d="M1112,1450 L1119,1453')
r('L1241,1380 L1243,1381"','L1241,1382"')
r('d="M1242,1382 L1257,1382"','d="M1241,1382 L1259,1382"')
r('d="M1112,1435 L1112,1450"','d="M1112,1434 L1112,1450"')
t,n=re.subn(r'(?s)<g id="closed-tunnels".*?</g>\n','',t); assert n==1
r('<path id="wall-t68969.1"','<path id="ledge-91" class="rm-s-wall" data-layer="walls" d="M1213,1050 L1212,1060"/>\n<path id="wall-t68969.1"')
assert t.count('"ledge-91"')==1
open(p,'w').write(t)
h=json.load(open('out/handoff.json'))
for e in h:
    if e['id']=='hut-tunnel-end':
        e['text']="The tunnel from the plateau hut ends about 20 yalms up in the hill side over the valley floor, so a ledge line (ledge-91) runs across its mouth at (1212,1055), as the remark tunnel-mouth-ledge-j8 asks. It is no wall. Whether people can jump down is not known: no red arrow. Only stumps of a rope bridge are left there, so no bridge is drawn. The tunnel beyond, to (1408,1056), is left out."
    if e['id'] in('palisade-east','palisade-west'):
        e.pop('meant',None)
        w,b=(('(1250,1382)',[1236,1372,1266,1392]) if e['id'].endswith('east') else ('(1112,1442)',[1102,1428,1122,1456]))
        e['applies_to']={'box':b}
        e['text']=f"The way ends at the palisade at {w}, one wall line. The tunnel behind it is taken out on purpose, as the remark behind-palisades-out asks: draw nothing there."
json.dump(h,open('out/handoff.json','w'),indent=1,ensure_ascii=False)
open('out/report.md','w').write('''# Cartographer's report, map 43/1, round r0 of the regeneration run

There were two remarks and no findings. Everything else in the drawing is as the last run left it.

**The remarks**
- tunnel-mouth-ledge-j8: done. A ledge line runs across the east mouth of the hut's tunnel, from (1213,1050) to (1212,1060), and joins the hill's edge on both sides. The height map has 20 yalms inside the mouth and 0 on the valley floor.
- behind-palisades-out: done. Both tunnels behind the palisades are out, floor and sides. Each way ends at its palisade with one wall line, at (1112,1434) to (1112,1450) and (1241,1382) to (1259,1382). The floor and the side walls beside them moved by up to 3 px to meet it.

**Left out on purpose**
- No red arrow at the tunnel mouth, as the remark says.
- The tunnel beyond the broken rope bridge, the river banks under about 6 px wide, crates, tree trunks and small rocks.

**Unsure**
- Whether people can jump down from the tunnel mouth. If they can, it needs a red arrow.
- The game map lets the south-east way end about 18 px farther south than the palisade line. The line stands where the remark has it.
- Still open from the last run: how strong the river's lines should be, whether the editors want the side caves, and whether people can get down to the low river banks.
''')

import re,json
p='out/drawing.svg'; s=open(p).read()
for i in 'floor-100 wall-74 wall-151 wall-136 wall-137 wall-205'.split():
    s,n=re.subn(r'<path id="%s"[^>]*/>\n'%i,'',s); assert n==1,i
def sub(a,b):
    global s
    assert s.count(a)==1,(a,s.count(a)); s=s.replace(a,b)
sub('L1394,699 L1369,693 L1364,673 L1366,662 L1364,653 L1361,660 L1357,668 L1353,690 L1348,695 L1344,696 L1338,692','L1394,699 L1378,694 L1378,700 L1370,708 L1350,708 L1342,700 L1342,694 L1338,692')
sub('L1338,692 L1344,696 L1346,696"','L1338,692 L1342,694"')
sub('M1378,695 L1394,699','M1378,694 L1394,699')
sub('M1342,692 L1342,700','M1342,694 L1342,700')
open(p,'w').write(s)
h=json.load(open('out/handoff.json'))
for x in h:
    if x['id']=='fort-tunnel-k5':
        x.pop('meant',None)
        x['text']="Row 17: the map ends at the closed gate in K-5, wall-ta0cec. The way and the tunnel that the original draws behind it are left out on purpose (E-11, finding F001). Nothing goes north of the gate: no floor, no decoration, no name."
    if x['id']=='places-unchanged':
        x['text']=x['text'].replace("Rows 2, 3, 14, 16 and 17 are the closed tunnels.","Rows 2, 3, 14 and 16 are the closed tunnels, row 17 lies behind the closed gate in K-5 and is not drawn.")
json.dump(h,open('out/handoff.json','w'),indent=1)
json.dump([{"id":"F001","reply":"fixed","text":"The map ends at the gate wall wall-ta0cec now. The way and the tunnel behind it are out, and floor-23 is cut back to the wall. The wall is whole and shares its end points with the cliff on both sides, at (1342, 694) and (1378, 694); its west end moved 2 px south for that, and the cliff end that poked past it is trimmed.","changed":["floor-100","wall-74","wall-151","wall-136","wall-137","wall-205","floor-23","wall-ta0cec","wall-t3d59c","wall-t2844d"]}],open('out/replies.json','w'),indent=1)
r=open('out/report.md').read()
r=r.replace("cartographer, r0\n\nThere were no remarks and no findings. The drawing","cartographer, r1\n\nThere were no remarks. r1 had one finding, F001, which is fixed. The drawing")
r=r.replace("- **Tunnel behind the gate in K-5** (row 17): it ends at its lid too.","- **Closed gate in K-5** (row 17, F001): the map ends at the gate wall. The way and the tunnel behind it are out, and the wall joins the cliff at both ends.")
r=re.sub(r"- \*\*K-5\*\*: nobody.*\n","",r)
open('out/report.md','w').write(r)

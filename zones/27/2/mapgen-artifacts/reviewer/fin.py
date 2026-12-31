import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="The remark sewer-channels-are-water is followed: the three sewer beds are pond water between their thin edges, the walkways stay floor, and the water ends open at all six flights of steps. The ten ponds, the ladder ledges with their arrows, the doors and the ways to 27/1 and 27/3 are as they should be. Nothing new was found."
d['remarks']={"cartographer:sewer-channels-are-water":"followed"}
d['new']=[]
d['changes']=[{"id":"F004","status":"fixed","why":"Settled by the remark sewer-channels-are-water. water-sewer-north, water-sewer-middle and water-sewer-east fill the beds in rm-f-pond, no floor is left in them, and ledge-1 to ledge-27 are the edges. Looked at in every cell the finding names."}]
json.dump(d,open(p,'w'),indent=1); print(len(d['coverage']))
r=open('out/report.md').read()
r="""# Review r0 of map 27/2, Phomiuna Aqueducts, regeneration ticket

All 78 cells looked at, no new finding. The remark sewer-channels-are-water is followed: water-sewer-north, water-sewer-middle and water-sewer-east fill the beds with the pond colour up to ledge-1 to ledge-27, the walkways stay floor, and the water ends open at the six flights of steps. That settles F004. The remarks hollows-with-water and ledges-at-ladder-openings still hold.

"""+r[r.index('## Routes'):]
def sub(a,b):
    global r
    assert r.count(a)==1,(r.count(a),a); r=r.replace(a,b)
def line(start,new):
    global r
    L=r.split('\n'); i=[k for k,x in enumerate(L) if x.startswith(start)]
    assert len(i)==1,(start,i); L[i[0]]=new; r='\n'.join(L)
sub("The steps and channel lines read as a low channel, not as walls. Clear.","Steps lead down into the water, which fills the channel; the thin edges do not read as walls. Clear.")
sub("Barred ends at I-3 and L-3 are closed. Clear.","Down the steps, then along or through the water. Barred ends at I-3 and L-3 are closed. Clear.")
sub("The barred end at H-10 is closed. Clear.","The way leads through the water or beside it. The barred end at H-10 is closed. Clear.")
sub("Barred ends at K-5, L-5 and L-9 are closed. Clear.","The channel has to be crossed; steps at K-6, M-5 and M-8 show the ways in and out. Barred ends at K-5, L-5 and L-9 are closed. Clear.")
line("- **Sewer channels.**","- **Do people wade through the sewer water?** The data calls it deep, and the ways to 27/3 in the east, to M-5 and between the crossing and the south hall lead through it. The steps down into it say yes; I could not check it in the game. The map shows the steps and no other sign.")
line("- **Same look as 27/1.**","- **Same look as 27/1.** The remark wants the channels alike on both maps. My folder has no drawing of 27/1, so that is for the zone review.")
line("- Reach is NOT OK","- Reach is NOT OK with six islands. Five are shut only by ledge-28 to ledge-33, where an earlier review saw ladders in 3D; I did not repeat that look. The sixth is the water between the middle and the south-west halls, as the handoff reach-at-ladders says. The 19 others are sewer walkways and the rooms behind the water, meant.")
open('out/report.md','w').write(r)

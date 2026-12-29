def sub(f,ps):
    s=open(f).read()
    for a,b in ps:
        assert s.count(a)==1,(f,a,s.count(a)); s=s.replace(a,b)
    open(f,'w').write(s)
sub('out/drawing.svg',[('M743,993 L744,989','M739,1000 L740,996 L742,992 L744,989'),('L817,1046 L808,1043"','L817,1046 L808,1043 L801,1040"'),('L746,1011 L748,1003"','L747,1010 L747,1003 L749,999 L752,994"')])
sub('scratch/build.py',[("'743,993 744,989","'739,1000 740,996 742,992 744,989"),("817,1046 808,1043'","817,1046 808,1043 801,1040'"),("746,1011 748,1003'","747,1010 747,1003 749,999 752,994'")])
sub('out/handoff.json',[("The ledge is open there on purpose and its ends taper.","The west slope climbs from its mouth in the north, near (749,988), to the south, the other from its mouth in the north-west, near (797,1044), to the south-east. The ledge runs on along both banks of each, and its tapering ends overlap on purpose, with the slope between them.")])
sub('out/report.md',[("# Report, cartographer, 66/2 r0\n\nNo remarks and no findings to answer.\n","""# Report, cartographer, 66/2 r1

**F001, fixed:** the ledge now follows both banks of the west slope, to (739,1000) and (752,994); the slope is open to the north between them. The same fault, smaller, was on the north bank of the south slope: that ledge now goes on to (801,1040).

Nothing else changed since r0. The rest of this report still holds.
"""),])
import json
json.dump([{"id":"F001","reply":"fixed","text":"Measured again: both banks are there. ledge-1 now goes on along the west bank to (739,1000), ledge-2 along the east bank to (752,994), both tapering, and the slope is open between them to the north. The north bank of the south slope also ran on further than drawn (at x 804 from -8.3 to -10.5 yalm within 2 px), so the other end of ledge-1 now goes on from (808,1043) to (801,1040).","changed":["ledge-1","ledge-2"]}],open('out/replies.json','w'),indent=1)

import json
def sub(f,ps):
    t=open(f).read()
    for a,b in ps: assert t.count(a)==1,(f,a); t=t.replace(a,b)
    open(f,'w').write(t)
sub('out/drawing.svg',[('<polygon id="wall-20" data-layer="walls" class="rm-s-wall" data-pit="1" points="1173,919 1176,927 1184,929 1192,925 1199,930 1205,931 1203,915 1194,911 1186,906"/>','<polyline id="wall-20" data-layer="walls" class="rm-s-wall" points="1173,919 1186,906 1194,911 1203,915 1205,931"/>')])
h=json.load(open('out/handoff.json'))
k=[e['id'] for e in h].index('east-cave-pit')
h[k]={"id":"east-cave-pool","for":["decorator","reviewer"],"text":"The hollow in the east cave is a pool, not a pit (F001). The wall stands only along the rock, from 1173,919 by 1186,906 to 1205,931. The floor ends at the water along 1173,919 1176,927 1184,929 1192,925 1199,930 1205,931 and has no line there on purpose: that side is the pool's edge, for the decorator to draw thin with the water (S-04). Until the water is drawn, the pool shows as bare paper.","applies_to":{"box":[1173,906,1206,932]}}
json.dump(h,open('out/handoff.json','w'),indent=1,ensure_ascii=False)
sub('out/report.md',[('# Report of the cartographer, map 66/3, round r0\n\nFirst drawing. There was no feedback and no finding.','# Report of the cartographer, map 66/3, round r1\n\nRound r1: F001 is fixed. The hollow in the east cave is a pool, so wall-20 has lost its pit mark and now runs only along the rock. The side towards the floor is left without a line for the decorator, who draws the water and its thin edge. Nothing else changed.\n\nThe rest of this report is from the first drawing, r0, which had no feedback and no finding.'),
('- The hollow in the east cave is marked as a pit. The data calls it water, but the 3D view shows a floor and no surface.\n','')])
json.dump([{"id":"F001","reply":"fixed","text":"You are right, the view shows the water's level edge. wall-20 has no data-pit any more and is an open line along the rock only, 1173,919 by 1186,906 to 1205,931, joined to wall-19 and wall-18. floor-10 is unchanged and leaves the water area free. The handoff east-cave-pool replaces east-cave-pit and gives the decorator the pool's edge.","changed":["wall-20"]}],open('out/replies.json','w'),indent=1)

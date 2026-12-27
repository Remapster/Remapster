import json
json.dump([{"id":"F001","reply":"fixed","text":"Right: the line ran outside the blocks. Both long sides of all four channels now follow the inner edge of the blocks, with a middle about 13 px wide between the two wider ends. The points are yours within 2 px, moved so that the two sides mirror each other. The rim in the hall and the far end are as they were. Checked on the texture, the height map and the game map at each channel.","changed":["ledge-tb6adb","ledge-7","ledge-tea994","ledge-tccf19"]}],open('out/replies.json','w'),indent=1)
p='out/handoff.json'; L=json.load(open(p))
for e in L:
    if e['id'].startswith('channel-'):
        e['text']+=" The middle is narrow on purpose: blocks stand on both sides of it, outside the line. Changed in r1, so the water has to follow the new line."
json.dump(L,open(p,'w'),indent=1)
p='out/report.md'; s=open(p).read()
s=s.replace("map 178/3, round r0\n\nThere were no remarks and no findings.","map 178/3, round r1\n\nThere were no remarks. One finding:\n- F001, fixed: the four side channels now have their narrow middle, along the inner edge of the blocks. Nothing else in the drawing changed.")
open(p,'w').write(s)

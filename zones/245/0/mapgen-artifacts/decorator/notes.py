import json
p='out/handoff.json'; h=json.load(open(p))
h.append({"id":"shop-leaders","for":["reviewer"],"applies_to":{"box":[1005,1089,1320,1440]},
"text":"The dots of Othon's Garments and Gems by Kshama stand where othon-dot and kshama-dot ask. Othon's dot is inside the drawn outline of room 458, but about 9 px off its data floor: the texture shows room floor there that the data leaves out. The leader of Gems by Kshama crosses the counter, as kshama-dot allows, and the outlines of the rooms and the passage stacked there. The bend of Waag-Deeg's leader moved 8 px east, to (1158,1310), to keep 12 px from it."})
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False)
p='out/report.md'; s=open(p).read()
a=s.index('## Findings'); b=s.index('## Remarks')
s=s[:a].replace(', r1',', regeneration run, r0')+"""## Changed in this run
- othon-dot: the dot is at (1090,1133), in the part of the room east of the dashed line. The bend (1208,1256) and the name did not move.
- kshama-dot: the dot is at (1012,1200), the bend at (1276,1430), and the name 24 px farther right. The leader passes about 6 px from the corner of room 463.
- Not asked for: the bend of Waag-Deeg's leader moved 8 px east, to (1158,1310). The new leader of Gems by Kshama came within 8 px of it, and N-11 asks for 12. Its dot and name did not move.

decor.svg is unchanged.

"""+s[b:]
s=s.replace("- stable-stalls:","- arches-thin: the four arches are as they were, thin brown decoration lines.\n- stable-stalls:")
s=s.replace("## Unsure\n","## Unsure\n- Othon's dot lies about 9 px off the data's floor of room 458, though inside its drawn outline: the texture shows floor there.\n- Waag-Deeg's leader leaves its room close to where the dashed line meets the wall, about 3 px from that corner. It did so before.\n")
open(p,'w').write(s)

import json
p='out/handoff.json'; h=json.load(open(p,encoding='utf-8'))
h=[e for e in h if e['id']!='strip-south-left-out']
h.append({"applies_to":{"box":[1240,1572,1332,1736]},"for":["decorator","reviewer"],"id":"strip-south-left-out","meant":True,
"text":"The narrow strip south of the round ledge in J-12 and J-13 is left out on purpose, lines and floor, as the remark strip-south-left-out asks. The walkable data still has it as floor; that is no gap to repair. The plateau's edge wall-t3841e now runs west to the rim (wall-t45409) and ends on it at 1306,1573. South of that line and of the rim is bare land: no stencil, arrow or label of the strip belongs there. This settles the decorator's handoff strip-south."})
json.dump(h,open(p,'w',encoding='utf-8'),indent=2,ensure_ascii=False)
p='out/report.md'; r=open(p,encoding='utf-8').read()
new='''# Marjami Ravine

## Regeneration run, r0
- **strip-south-left-out** (J-12, J-13): done as written. The strip south of the round pit is gone, lines and floor. The plateau's edge (wall-t3841e) runs on west through 1320,1588 and 1313,1582 and ends on the pit's rim at 1306,1573; floor-4 follows the same points. The rim (wall-t45409), wall-29 and the pit's floor (floor-12) are as they were.
- Nothing else in the drawing changed. The handoff has a new entry for the decorator and the reviewer; the rest of it still holds.

### Unsure
- The west side of the pit (wall-29) is still pale, as a part nobody can reach. The remark says people could drop into the pit from the strip, but that nobody gets onto the strip. Whether one can drop in from the plateau is not said. If so, the pit counts as reached (F-03) and wall-29 should be at full strength.

# Run for ticket #84
'''
assert r.startswith('# Marjami Ravine\n\n## Run for ticket #84, r0\n')
r=new+'\n## r0\n'+r.split('## Run for ticket #84, r0\n',1)[1]
open(p,'w',encoding='utf-8').write(r)

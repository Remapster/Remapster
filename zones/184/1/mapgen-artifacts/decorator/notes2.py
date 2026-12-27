import json
p='out/handoff.json'; h=[e for e in json.load(open(p)) if e['id']!='first-floor-line']
json.dump(h,open(p,'w'),indent=1)
json.dump([{"id":"F003","reply":"fixed","text":"\"First Floor\" is now a place label centred at (1024, 416), the type and position the finding gives for Basement on 184/15. The game map's tildes are left off as ornament.","changed":["place.first-floor"]}],open('out/replies.json','w'),indent=1)
p='out/report.md'; s=open(p).read()
s='\n'.join(l for l in s.split('\n') if 'first-floor-line' not in l)
s=s.replace('round r1\n','round r2\n',1).replace('No remarks and no findings to answer.','One finding answered: F003. No remarks.').replace('- Label: Qufim Island, where the game map prints it. The game map names no other place.','- Labels: Qufim Island and First Floor, where the game map prints them. It prints no other name but the title.')
s=s.rstrip()+'\n\n## Round r2\n- F003: "First Floor" added as a place label at (1024, 416), without the tildes of the game map. I had left it to the title before.\n'
open(p,'w').write(s)

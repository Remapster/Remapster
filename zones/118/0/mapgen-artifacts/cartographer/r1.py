import json
h=json.load(open('out/handoff.json'))
for x in h:
    if x['id']=='widened-necks':
        x['text']=x['text'].replace('are only 6 to 10 px','are only 5 to 10 px').replace('and on the road to Mhaura.','on the way to the southwest overlook near (721, 1197), and on the road to Mhaura.')
        x['applies_to']['box']=[484,734,1176,1226]
    if x['id']=='plateau-banks':
        x['text']='The short lines inside the plateau and in the western hollow stand exactly where the walkable floor is broken by a steep bank, each break of 7 px or more. Between them people walk up the same bank, so the gaps are right and the loose ends are meant. The game map does not draw them.'
        x['applies_to']['box']=[656,826,1300,1126]
    if x['id']=='lighthouse-and-hills': x['text']=x['text'].replace('Kibuba Lighthouse','the lighthouse')
json.dump(h,open('out/handoff.json','w'),indent=1)
json.dump([
{"id":"F003","reply":"fixed","text":"The two walls now stand 12 px or more apart along the narrow part, and a clear strip of floor shows all the way to the overlook in the preview. I measured the rest of the main floor for the same fault: no way on it is narrower than 8 px between its lines.","changed":["wall-t09adf","wall-t582aa","floor-3"]},
{"id":"F004","reply":"fixed","text":"The short line now stands at (701, 1104) to (708, 1105), and the way between is open. ledge-t7b5a6 is set to its break as well, (657, 1124) round to (675, 1105).","changed":["ledge-t83849","ledge-t7b5a6"]},
{"id":"F005","reply":"fixed","text":"One rule for all banks: a line where the walkable floor is broken for 7 px or more, and only there. The two lines start at their breaks, and the four breaks at y 828, 860, 893 and 988 have a line. ledge-t2136c is set to its break too. The bank near (1073, 960) had the same fault, a line across floor people walk on: it is now two lines, ledge-tf4a77 and wall-27.","changed":["ledge-t0541c","ledge-tde5c1","ledge-t2136c","ledge-tf4a77","wall-23","wall-24","wall-25","wall-26","wall-27"]}
],open('out/replies.json','w'),indent=1)
r=open('out/report.md').read()
r=r.replace('round r0\n\nFirst drawing. There were no remarks and no findings.','rounds r0 and r1\n\nThere were no remarks. Round r1 answers three findings.\n\n## Round r1\n\n- F003: the walls on the way to the southwest overlook are moved apart, so the way reads as open.\n- F004 and F005: every short bank line now stands where the walkable floor is broken for 7 px or more, and nowhere else. Five short lines are new. The bank near (1073, 960) follows the same rule, though no finding named it.')
r=r.replace('- The short lines inside the plateau and the western hollow. The banks are real, 5 to 7 yalms, but people walk up beside them and the game map draws nothing. The check calls their ends loose.','- The short lines inside the plateau and the western hollow. They are right by the data, but so short and far apart that they look like stray marks, and the game map draws nothing there. The check calls their ends loose.')
open('out/report.md','w').write(r)

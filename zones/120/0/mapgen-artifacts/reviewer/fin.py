import json
p='out/review-delta.json'; d=json.load(open(p))
d['new']=[f for f in d['new'] if f['ids']!=['ledge-tbf549']]
c=d['coverage']
c['H-7']="Road fork, free-standing walls right; ledge-tbf549 is a real cliff in 3D though the walkable floor has no break there"
c['H-11']="Way to Garlaige Citadel dashed and fading, arrow at its end; the name's box is 2.3 px from wall-14, its letters keep clear, so fine"
c['K-11']="Winding way south follows the cliff foot, open to its end; the letters of Garlaige Citadel stay well clear of wall-15"
c['J-10']="Ledge round the sunken hollow stops half way, raised; way to Garlaige Citadel open, sides dashed"
c['J-6']="Three craters right; ledge-t72db4 ends before its drop does, raised"
c['K-6']="Two craters and the east wall right; ledge-tebb61 ends too early, raised with J-6"
c['I-7']="Road, fort and mountain edge right; ledge-t9485e ends too early, raised with J-6"
c['J-7']="Road bends as the texture has it; ledge-t6eb77 ends too early, raised with J-6"
c['K-9']="Road, tower and fort right; ledge-t7384b ends too early, raised with J-6"
c['L-9']="East wall right; the corner of the ledge from K-9 at (1485,1110) is missing, raised with J-6"
c['H-10']="Fort right; ledge-t8392c lacks its piece south of (1072,1262), raised with J-6"
c['E-7']="Bridge meets the beach, way open; straight darker edge where the floor ends, raised as low"
c['K-9']+="; tower fill under its outline is fine"
for k in ('M-13','N-13','M-14'): c[k]="Only the game map's compass is here; ours stands at the top left, so nothing is missing"
for f in d['new']:
    if f['cell']=='J-6/b4': f['text']=f['text'].replace('Also in: I-7, K-8, K-6, K-9, L-9, H-10.','Also in: I-7, J-7, K-7, K-6, K-9, L-9, H-10.')
d['summary']="The map reads well: coast, exits, bridges, road, forts, towers and names are all there and at the right place. One way round a rock in L-7 looks closed, and several terrace ledges, above all round the hollow in J-10, stop before the drop does. The rest is small."
json.dump(d,open(p,'w'),indent=1)
print(len(c),[(f['cell'],f['severity'],f['role']) for f in d['new']])

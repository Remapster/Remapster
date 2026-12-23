import json
P='out/review-delta.json'; d=json.load(open(P))
d['new']=[f for f in d['new'] if not f['title'].startswith('The piece between the two truss feet')]
for f in d['new']:
    if f['title'].startswith('Three leaders'):
        f['cell']='C-10/a3'; f['text']=f['text'].replace('Also in: B-6, C-6, D-14, E-14.','Also in: B-6, C-6, D-14.')
    f['text']=f['text'].replace('some 8 px before its foot','a few px before its foot')
d['coverage']['C-9']="bank right, but its line runs through the southern truss foot (finding); the lattice the game's map has between the feet is not in the data, right to leave out"
json.dump(d,open(P,'w'),indent=1,ensure_ascii=False); print(len(d['coverage']),len(d['new']),d['notes'],d['summary'])
n=open('out/notes.md').read()
a=n.index('- The bar between'); b=n.index('- Port Bastok road')
n=n[:a]+"- The game's map draws a latticed bar between the two southern truss feet. The texture and height maps have only water there, so I did not ask for it.\n"+n[b:]
open('out/notes.md','w').write(n)

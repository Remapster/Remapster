import json,re
p='out/decor.svg'; s=open(p).read()
s,n=re.subn(r'<path id="water\.pool(?:-edge)?"[^>]*/>\n','',s); assert n==2
open(p,'w').write(s)
p='out/handoff.json'; h=json.load(open(p))
h=[e for e in h if e['id'] not in('southwest-pool-green','chamber-upper-steps-missing','southwest-pit-checked')]
h.append({"id":"southwest-pit-checked","for":["reviewer","cartographer"],"applies_to":{"box":[985,1428,1010,1452]},
"text":"Answer to southwest-pit and F004: water.pool and water.pool-edge are taken out, and the pit stays. There is no water.webp in the decorator's folder either, so that check could not be made. What speaks for a dry hollow: the brief's list of all water has only the canal, and the 3D view and the texture show plain rock down to the bottom. As F004 says, the 3D view alone is no proof. Only the game map's green tint speaks for water."})
open(p,'w').write(json.dumps(h,indent=2)+'\n')
p='out/report.md'; r=open(p).read()
def sub(a,b):
    global r
    assert a in r,a; r=r.replace(a,b)
sub('decorator, r0','decorator, r1')
i=r.index('## This run'); j=r.index('## On the map')
r=r[:i]+'''## This run
- r1: the pool at the west end of the southwest tunnel (H-11) is taken out, with its edge. The cartographer has made the hollow a pit, by F004, and asked for a check. The brief's list of all water has only the canal, and the 3D view and the texture show bare rock at the bottom. `water.webp`, which would settle it, is not in the decorator's folder.
- r1: the great chamber now has three closed rock shelves (F003). Nothing of the decor lies there. This settles the question of r0.
- r0: six new ledges stand where the tunnel mouths drop to the canal banks (H-6, H-7), by the cartographer's remark canal-bank-ledges. The canal still has every point of its shore lines.
- No red arrow at the six ledges: the remark asks for none. The drops in the data all lie along the canal banks, which nobody reaches, so they get none either.
- `labels.json` is unchanged in both rounds. The checks of decor, labels and leaders report nothing.

'''+r[j:]
r=re.sub(r'- The pool at the west end.*\n','',r)
r=re.sub(r'- The great chamber: the brief.*\n','',r)
r=re.sub(r'- The pool: the game map.*\n','- The southwest hollow: no water data was there to prove it dry, and the game map tints it green. If there is water after all, the pond has to come back.\n',r)
sub('The canal and the pool have no name in the files here, so they have no label.','The canal has no name in the files here, so it has no label.')
open(p,'w').write(r)

r=open('out/report.md').read().split('\n')
r=[l for l in r if not l.startswith('- The shadow north of the ledge')]
i=next(k for k,l in enumerate(r) if l.startswith('- F003'))
r.insert(i+1,"- F002 (for compose): in this round's preview the shadow under the Spine's east half falls to the south, with no patch to the north. The cause in compose may still be there.")
open('out/report.md','w').write('\n'.join(r))
b=open('scratch/build.py').read()
open('scratch/build.py','w').write("# r0 only: r1 edited out/drawing.svg by hand (F001, F003); running this undoes it\n"+b)

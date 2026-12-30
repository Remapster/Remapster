import json
p='out/handoff.json'; h=json.load(open(p))
out=[]
for e in h:
    if e['id']=='one-way-z1t2': continue
    if e['id'] in('drop-g8','drop-h8'):
        g=e['id']=='drop-g8'
        e={"applies_to":e["applies_to"],"for":["decorator","reviewer"],"id":"slope-g8" if g else "slope-h7",
         "text":("No line crosses the tunnel here any more (ledge-%s is out): the editors' remark no-tunnel-ledges says it is a slope people walk both ways. The height map still shows a step of about 3 yalm. It is plain open floor, so it takes no red arrow."%("156" if g else "157"))}
    out.append(e)
json.dump(out,open(p,'w'),indent=2,ensure_ascii=False); open(p,'a').write('\n')
p='out/report.md'; t=open(p).read()
i=t.index('## This round'); j=t.index('## The round before (r1)')
new='''## This round
- no-tunnel-ledges, done: ledge-156 (G-8) and ledge-157 (H-7) are out, and both tunnels go on as plain open floor. The nine other lines across tunnels stay, those at I-8 and K-9 too.
- The exit z1t2 can now be reached from the other exits, so its note in the handoff is gone. The notes on the two drops now say that these are slopes and take no red arrow.
- The reason of the ticket (#334, the red arrows' glow and tail) is about the arrows: nothing in my files changes for it.

## The last run, r2
'''
t=t[:i]+new+t[j:].replace('## The round before (r1)','## The last run, r1') if False else t[:i]+new+t[i+len('## This round\n'):].replace('## The round before (r1)','## The last run, r1')
t=t.replace('# Report: 65/1, r2','# Report: 65/1, r0 of the regeneration').replace('11 lines cross a tunnel','Nine lines cross a tunnel')
t='\n'.join(l for l in t.split('\n') if not l.startswith(('- drop-g8:','- drop-h8:')))
t=t.replace('- drop-g8, drop-h8, drop-i8 and drop-k9 are not in the traced lines. I drew them from the height map and pictures in 3D. If people can walk up there, take the line out.','- drop-i8 and drop-k9 are not in the traced lines. I drew them from the height map and pictures in 3D, as I had the two that are out now. The remark no-tunnel-ledges keeps them.')
open(p,'w').write(t)

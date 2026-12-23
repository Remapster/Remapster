import re,json
s=open('out/drawing.svg').read()
def sub(i,old,new,end=False):
    global s
    m=re.search(rf'(id="{i}"[^>]* d=")([^"]*)"',s); d=m[2]
    assert (d.endswith(old) if end else d.startswith(old)),(i,d)
    d=d[:-len(old)]+new if end else new+d[len(old):]
    s=s[:m.start(2)]+d+s[m.end(2):]
sub('wall-td376d','M979,890','M987,890'); sub('wall-td134b','L1005,890','L997,890',1)
sub('wall-t0fed4','M890,1069','M890,1061'); sub('wall-t87079','L890,1030','L890,1030 L890,1051',1)
sub('wall-t1dcb0','M890,1030 L890,1043','M890,1043')
sub('wall-t18738','M1158,979','M1158,987'); sub('wall-tba11d','L1158,1005','L1158,997',1)
sub('wall-t9f2fb','M1030,1171','M1030,1179'); sub('wall-ta9b3c','L1030,1197','L1030,1189',1)
sub('wall-td376d','L1082,851','L1082,859',1)
sub('wall-2','M1082,877 L1171,877 L1171,915 L1082,915 Z','M1082,869 L1082,915 L1171,915 L1171,877 L1082,877')
sub('wall-t0fed4','L851,966','L859,966',1)
sub('wall-6','M877,877 L915,877 L915,966 L877,966 Z','M869,966 L915,966 L915,877 L877,877 L877,966')
sub('wall-t18738','L1197,1082','L1189,1082',1)
sub('wall-4','M1133,1082 L1171,1082 L1171,1171 L1133,1171 Z','M1179,1082 L1133,1082 L1133,1171 L1171,1171 L1171,1082')
open('out/drawing.svg','w').write(s)
h=json.load(open('out/handoff.json'))
for e in h:
    if e['id']=='door-jambs':
        e['id']='narrow-doorways'; e['for']=['decorator','reviewer']
        e['text']="By note narrow-doorways, seven doorways are drawn at their measured width of 10 px, though the game's map shows them at full width: (992,890), (890,1056), (1158,992), (1030,1184), and the ways to the loops at (1082,864), (864,966), (1184,1082). They are open, not gaps to close. The south hall, the staircase corridor and the passages between paired rooms are full width in the data. The far leg of each loop stays at full width: it has no measured geometry. Pillars along the halls are left out."
json.dump(h,open('out/handoff.json','w'),indent=1)
n=open('out/notes.md').read().replace('# Map 9/8, round 1\n\nNo notes and no findings to answer.','''# Map 9/8

## Round 2

- `narrow-doorways`: done. Seven doorways now have walls beside a 10 px opening: north, west and east hall, the two south rooms, and the measured way to each loop. Each was measured across the opening. The south hall, the staircase corridor and the passages between paired rooms do not narrow in the data and stay as drawn, as do the far legs of the loops.
- Wall ends stand on the measured edges, as all walls do, so the 3 px line takes about 3 px off the clear opening on the finished map.
- No findings to answer.

## The drawing''').replace('in the data, door jambs, hall pillars','in the data, hall pillars')
open('out/notes.md','w').write(n)

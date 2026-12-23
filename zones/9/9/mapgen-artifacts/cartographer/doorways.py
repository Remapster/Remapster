import json
p='out/drawing.svg';t=open(p).read()
def r(a,b):
    global t
    assert t.count(a)==1,(a,t.count(a)); t=t.replace(a,b)
def end(i,old,new,start=False):
    k=t.index(f'id="{i}"');s=t.index(' d="',k)+4;e=t.index('"',s);d=t[s:e]
    if start:
        assert d.startswith('M'+old+' '); n='M'+new+d[len(old)+1:]
    else:
        assert d.endswith(' L'+old); n=d[:-len(old)]+new
    globals()['t']=t[:s]+n+t[e:]
end('wall-t23ecc','941,966','933,966',1); end('wall-tbf25f','851,966','859,966')
end('wall-tb6a0d','890,1043','890,1051'); end('wall-td37df','890,1069','890,1061',1)
end('wall-t3a3b4','979,890','987,890',1); end('wall-t9de65','1005,890','997,890')
end('wall-t0b08e','1082,851','1082,859'); end('wall-te1251','1082,941','1082,933',1)
end('wall-td03ff','1158,979','1158,987',1); end('wall-t38603','1158,1005','1158,997')
end('wall-ta58d6','1197,1082','1189,1082'); end('wall-t81c3a','1107,1082','1115,1082',1)
w=lambda i,d:f'\n<path id="{i}" class="rm-s-wall_built" data-layer="walls" d="{d}"/>'
r('d="M877,877 L915,877 L915,966 L877,966 Z"/>','d="M877,966 L877,877 L915,877 L915,966"/>'+w('wall-t691fa','M869,966 L923,966'))
r('d="M1082,877 L1171,877 L1171,915 L1082,915 Z"/>','d="M1082,877 L1171,877 L1171,915 L1082,915"/>'+w('wall-te88dd','M1082,869 L1082,923'))
r('d="M1133,1082 L1171,1082 L1171,1171 L1133,1171 Z"/>','d="M1171,1082 L1171,1171 L1133,1171 L1133,1082"/>'+w('wall-te5044','M1125,1082 L1179,1082'))
open(p,'w').write(t)
h=json.load(open('out/handoff.json'))
for x in h:
    if x['id']=='openings-full-width':
        x['id']='doorways-measured'
        x['text']="By the note narrow-doorways, the nine doorways between corridors and rooms are drawn at their measured width of 10 px, with a short wall on each side, although the game's map draws them open at full width. The south square room has no such narrowing in the data (its corridor and its west arch are open at full width), and the southwest wing has no data here, so both stay open at full width."
json.dump(h,open('out/handoff.json','w'),indent=1)
n=open('out/notes.md').read()
a=n.index('- Corridors open into rooms');b=n.index('\n',a)
n=n[:a]+"- Note narrow-doorways (round 2): done. Nine doorways, each measured at 10 px, now have walls beside the opening: two on each of the three loops, and one each at the north, east and west square rooms. Not changed: the south square room (no narrowing in the data) and the southwest wing (no data here)."+n[b:]
n=n.replace(' The narrow doorways may be worth drawing if a reader needs them.',' If the southwest wing has narrow doorways too, this map\'s data cannot show it.').replace('- No notes from people and no findings this round.','- No findings so far.').replace(', round 1',', rounds 1 and 2')
open('out/notes.md','w').write(n)

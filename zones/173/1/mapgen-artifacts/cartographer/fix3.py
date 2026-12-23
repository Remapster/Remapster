s=open('scratch/build.py').read()
def r(a,b):
    global s
    assert s.count(a)==1,(a,s.count(a)); s=s.replace(a,b)
r('164,1258 180,1262 194,1269 206,1266 222,1272','164,1258 177,1257 184,1244 194,1252 206,1246 213,1262 222,1272')
r('PITS="186,1224 200,1223 208,1234 206,1246 194,1252 184,1244 183,1232"','PITS="184,1244 183,1232 186,1224 200,1223 208,1234 206,1246"')
r("w('ledge-3',PITS,True)","w('ledge-3',PITS)")
r("[ISLE,PITS,POOLS","[ISLE,POOLS")
r("a,b=ring.index((727,1316))","""i=ring.index((206,1246)); assert ring[i+2]==(184,1244)
ring[i+1:i+2]=P(PITS)[1:-1][::-1]
a,b=ring.index((727,1316))""")
r("""w('ledge-2',PITN)""","""w('ledge-2',PITN)""")
r("g('ways-out'","""def hid(i,s): return w(i,s).replace('"walls"','"walls-hidden"')
G[-1]=G[-1].replace('\\n</g>','\\n'+'\\n'.join([hid('wall-6','306,1183 320,1186 334,1183'),hid('wall-7','304,1258 322,1261 340,1257'),hid('wall-8','818,1054 834,1057 848,1053'),hid('wall-9','818,1121 832,1118 848,1118')])+'\\n</g>')
g('ways-out'""")
a=s.index("def w(i"); b=s.index("\n",a); line=s[a:b+1]; s=s[:a]+s[b+1:]; s=s.replace("g('tunnel-floor'",line+"g('tunnel-floor'",1)
open('scratch/build.py','w').write(s)
import json
p='out/handoff.json'; h=json.load(open(p))
for x in h:
    if x['id']=='west-pits': x['text']="Two deep dark pits in the cavern floor with a natural rock bridge between them, seen in the 3D view and drawn dark on the game's map. They are cut out of the floor on purpose. Both open into the wall: the south rim of the south pit is the cavern wall. They want a dark fill."
    if x['id']=='bridges-and-ledges': x['text']+=" The dashes under each bridge are the edges of the low hall running on below."
json.dump(h,open(p,'w'),indent=1)
json.dump([
{"id":"F005","reply":"fixed","text":"The three tone heights are cleared, so the tones come from the map's own heights and the hall has the plain floor colour. The dark patches on the bridges and the tone edge near (1222, 1040) are gone in the preview.","changed":[]},
{"id":"F002","reply":"fixed","text":"New 3D views from (155, 1240), (240, 1245) and above show the rock rising as a bank from the south rim. The wall now comes in to the rim and follows it from (184, 1244) to (206, 1246); no floor is left between them.","changed":["wall-tf4e81","ledge-3","floor-1"]},
{"id":"F006","reply":"fixed","text":"Four short lines on walls-hidden carry the hall's edges on under both rock bridges.","changed":["wall-6","wall-7","wall-8","wall-9"]}],open('out/replies.json','w'),indent=1)
n=open('out/notes.md').read().replace("- Floor tone set so that the low cavern reads a step darker than the ledges.\n","")
n+="""
# Round 2

- F005: hand-set tone heights cleared; the hall is plain, as on map 173/2.
- F002: the wall now meets the south rim of the south pit.
- F006: dashed hall edges added under both rock bridges.
"""
open('out/notes.md','w').write(n)

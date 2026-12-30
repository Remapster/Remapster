import json,re
f='out/drawing.svg'; s=open(f).read()
s,n=re.subn(r'<path id="ledge-12"[^>]*/>\n','',s); assert n==1
a='L500 1493 L522 1493"'; assert s.count(a)==1; s=s.replace(a,'L500 1493 L524 1493"'); open(f,'w').write(s)
h=json.load(open('out/handoff.json')); H={e['id']:e for e in h}
H['mouth-drops']['for']=['decorator','reviewer','editor']
H['mouth-drops']['text']="Seven covered ways open about 2.8 yalm up in a trench wall. A ledge (ledge-5 to ledge-11) crosses each mouth; without a red one-way arrow the way would look shut. Each needs one (E-09), pointing into the trench: z3hu (717, 821) north; z3hs (790, 784) west; z3hg (981, 1198) west; z3hi (880, 1130) south; z3hk (1269, 911) west; z3hq (459, 1263) east; z3ho (491, 1360) east. The data finds no way back up, except at z3ho. In doubt: beside each of the mouths whose heights I read there is a small landing in the corner, level with the sill, with a slope of about 43 degrees up to it. It ends about 1.5 yalm short of the opening. Whether people can step across could only be tried in the game; if they can, the ledges and red arrows go, and the mouths are open as at z3hc."
i=h.index(H['mouth-drops'])
h.insert(i+1,{'id':'plateau-mouth-open','for':['decorator','reviewer'],'applies_to':{'box':[518,1484,536,1497]},'text':"The mouth of the way to z3hc is open: steps climb along the wall from about (522, 1492) to a landing at (527, 1492), level with the covered way. It is no one-way drop and needs no red arrow. The 2.8 yalm drop at the landing's north side, y 1490, has no line, as it would cross the mouth."})
st=H['steps-in-ruins']; st['text']+=" At the plateau ruin a short flight climbs east along the south wall, from about (522, 1492) to (527, 1492)."
json.dump(h,open('out/handoff.json','w'),indent=1,ensure_ascii=False)
json.dump([{'id':'F008','reply':'fixed','text':"ledge-12 is gone. The mouth is open between the two dashed sides, x 524 to 532: wall-175 now ends at (524, 1493), and wall-177 was already at the east side and stays as it was. You are right about the steps; I had read only one line of heights through the middle of the mouth, which misses them. I then looked at the other seven mouths: they have no such steps in front of the opening, so their ledges stay. The doubt that is left there is in my handoff mouth-drops.",'changed':['ledge-12','wall-175']}],open('out/replies.json','w'),indent=1)
r=open('out/report.md').read()
def sub(a,b):
    global r
    assert r.count(a)==1,a; r=r.replace(a,b)
sub('regeneration of 2026-12-30, round r0','regeneration of 2026-12-30, round r1')
sub("There was no feedback for the cartographer. One finding was open:\n\n","There was no feedback for the cartographer. Round r1 had one finding:\n\n- **F008:** fixed. The mouth of the way to z3hc, in the plateau ruin, is open again. Steps lead up to it beside the drop, which I had missed.\n\nThe rest is from round r0, brought up to date.\n\n")
sub("Eight open about 2.8 yalm up in a trench wall. Each has a ledge across it now, and needs a red arrow from the decorator.","Seven open about 2.8 yalm up in a trench wall. Each has a ledge across it, and needs a red arrow from the decorator. The eighth, z3hc, has steps and is open.")
sub("I chose the line, since people cannot get back up. An editor may see it the other way.","I chose the line, since the data finds no way back up at six of the seven. An editor may see it the other way.")
sub("For z3ho the data says there is a way back up. I could not try it in the game.","For z3ho the data says there is a way back up. In the corner beside the mouths a steep slope also leads to a small landing, which ends about 1.5 yalm short of the opening. Whether people can step across has to be tried in the game.")
open('out/report.md','w').write(r)

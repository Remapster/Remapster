import json
print(json.load(open('round.json')).get('new_remarks'))
p='out/review-delta.json';d=json.load(open(p))
d['summary']="Both findings of r0 are fixed: the leader of Abyssea - Vunkerl leaves the mouth of the tunnel to Carpenters' Landing free, and Jugner Forest [S] stands east of Vadout Brook, so nothing lies across the way to Davoi. Only these two names changed. Every exit is open and named, and nothing new is wrong."
d['remarks']={};d['new']=[]
d['changes']=[
{"id":"F009","status":"fixed","why":"The leader bends at 1273,984 and runs level over the floor to the name. It crosses only wall-tefd77 at 1325,984, some 11 px north of the tunnel's mouth, which is open now. The name is clear of Carpenters' Landing below it."},
{"id":"F010","status":"fixed","why":"The name stands in two lines on bare paper between the rivers. Its leader crosses the brook and one wall, wall-tf8aef, and passes clear over tree-41. The way to Davoi is free from wall to wall."}]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False);print(len(d['coverage']))
r=open('out/report.md').read()
def s(a,b):
    global r
    assert a in r,a
    r=r.replace(a,b)
s("# Review r0 of","# Review r1 of")
s("The four changed remarks are followed. Two new findings, both medium and both for the decorator: the leaders of Abyssea - Vunkerl (J-8) and Jugner Forest [S] (G-11).","F009 and F010 are fixed. There is no new finding. The four changed remarks are still followed; only the two names moved since r0.")
s("the tunnel is right, but the leader of Abyssea - Vunkerl lies across its mouth. Raised.","clear, the tunnel's mouth is open. The leader of Abyssea - Vunkerl passes north of it now (F009).")
s("open, but the leader of Jugner Forest [S] lies across it at G-11. Raised.","clear, nothing lies across it at G-11 any more (F010).")
i=r.index("- Both leaders belong");j=r.index("- Behind ledge-300")
r=r[:i]+"- The leader of Abyssea - Vunkerl still passes some 11 px in front of the tunnel's mouth. It reads as a leader to me, with its dot and its bend, so I accept it.\n"+r[j:]
s("Labels: the 12 in labels.json are clear.","Labels: all 14 are clear; the two moved names are in labels.json now.")
s("- Leaders: the two","- Leaders: those of the two moved names cross one wall each. The two")
open('out/report.md','w').write(r)

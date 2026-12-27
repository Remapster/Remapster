import json,sys
t=json.load(open('out/trim.json'))
def w(n,ops):
    t['trims'][0]['ops']=ops; json.dump(t,open('scratch/%s.json'%n,'w'))
cut=lambda a:{"op":"cut","above":a,"why":"x"}
nf={"op":"notfloor","box":[229,229,267,267],"h":[-15.6,7],"why":"x"}
for a in (1,2,5,8): w('a%d'%a,[cut(a)])
for a in (1,2,3,5,8): w('n%d'%a,[cut(a),nf])

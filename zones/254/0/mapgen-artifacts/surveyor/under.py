import json,subprocess,re
t=json.load(open('scratch/trim-r0.json'));f=t['trims'][0]
o=subprocess.run(['./mg','extract','hidden','254','--trim','field','--as-selectors'],capture_output=True,text=True).stdout.splitlines()
name={}
for l in open('scratch/all.txt'):
    p=[x.strip() for x in l.split('|')]
    if len(p)>3: name[p[0]]=p[1]
sel=[];ids=[]
for i,l in enumerate(o):
    m=re.match(r'# blob (\d+): ([\d.]+)',l)
    if not m or float(m[2])<9: continue
    s=json.loads(o[i+1]);d=json.loads(o[i+2])['ids'];b=s['box']
    if 311<b[0]<313: continue   # J-9: ground buried under the way, no rock
    print(m[0],b,[(x,name[x]) for x in d])
    sel.append({"source":"main","level":0,"box":b,"h":s['h']}); ids+=[x for x in d if name[x].startswith('kabuse')]
f['exclude']=sel
f['why']+='; the ground under the cliff rocks is in under-rocks'
u={"name":"under-rocks","why":"the ground under the cliff rocks at the edges of the map, which the data counts as floor; field shows the rocks themselves",
"target":sel,"ops":[f['ops'][0],{"op":"drop","ids":sorted(set(ids),key=lambda x:int(x[2:])),"why":"the cliff rocks (kabuse) that stand over this ground"}]}
t['trims']=[f,u]
json.dump(t,open('out/trim.json','w'),indent=1)

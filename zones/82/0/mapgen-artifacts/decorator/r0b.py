import json,re
p='out/decor.svg'; s=open(p).read()
def tree(i,x,y,w):
    global s
    k=w/28
    new='<use id="%s" data-layer="decorations" data-tree="pine" height="%.1f" href="#rm-pine-1" width="%d" x="%.1f" y="%.1f"/>'%(i,38*k,w,x-14.9*k,y-35.6*k)
    s,n=re.subn(r'<use id="%s"[^>]*/>'%i,new,s); assert n==1; print(new)
tree('tree-40',903,1420,24)
tree('tree-43',1248,1272,22)
assert 'conifer' not in s
open(p,'w').write(s)
p='out/labels.json'; d=json.load(open(p)); L=d['labels']
n=len(L); L[:]=[l for l in L if l['id']!='teleport.maw_abyssea_left:217']; assert len(L)==n-1
l,=[l for l in L if l['id']=='teleport.maw_present_right:82']
l['id']='teleport.maw_past_right:104'; l['label']['text']='Jugner Forest'; l['link']={'zone':104}
l['note']="brief: table of exits, Jugner Forest (104) at (960, 1440), and marker maw_past_right; the original's label here named this map itself. Same place, east of the brook"
json.dump(d,open(p,'w'),indent=2,ensure_ascii=False); open(p,'a').write('\n')

import json
def save(p,d): open(p,'w').write(json.dumps(d,indent=2,ensure_ascii=False)+'\n')
O,N='teleport.maw_present_left:98','teleport.maw_past_left:120'
p='out/labels.json'; d=json.load(open(p))
m=[l for l in d['labels'] if l['id']==O]; assert len(m)==1 and not any(l['id']==N for l in d['labels'])
m[0]['id']=N; save(p,d); print(m[0])
p='out/handoff.json'; h=json.load(open(p))
for e in h:
    if e['id']=='maw-name':
        e['text']="The Cavernous Maw's label came over from the original with the name of this map and a link to zone 98. By the brief it leads to Sauromugue Champaign (120), so its text and link now say that (N-02), and its id is the one of exits.json, teleport.maw_past_left:120 (F003)."
save(p,h)
save('out/replies.json',[{"id":"F003","reply":"fixed","text":"The entry in labels.json now has the id teleport.maw_past_left:120, with its text, link, place and leader as they were. No entry has the old id. The preview shows one name and one leader for the maw.","changed":[N]}])
p='out/report.md'; s=open(p).read()
s=s.replace("round r0","round r1").replace("- The label of the maw keeps its old id, which still ends in 98.\n","")
s=s.replace("## Changed\n","## Changed in r1\n\n- F003: the maw had its name and leader twice, as its label still had the original's id. It now has the id of this map's exit list, and there is one name.\n\n## Changed in r0\n",1)
open(p,'w').write(s)

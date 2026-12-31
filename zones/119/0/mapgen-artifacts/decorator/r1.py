import json
def dump(p,d):
    open(p,'w').write(json.dumps(d,indent=2,ensure_ascii=False)+'\n')
p='out/labels.json'; d=json.load(open(p)); d['labels']=[l for l in d['labels'] if l['id']!='teleport.maw']; dump(p,d)
p='out/handoff.json'; d=[e for e in json.load(open(p)) if e['id']!='maw-name']; dump(p,d)
dump('out/replies.json',[{"id":"F005","reply":"fixed","text":"teleport.maw is taken out of labels.json and the entry maw-name out of the handoff. The name that mg places, teleport.maw_present_left:97, is left where it is and is now the only one.","changed":["teleport.maw"]}])
p='out/report.md'; s=open(p).read()
a=s.index('## Added'); b=s.index('## Kept'); 
s=s[:a]+"## Findings of r0\n- **F005**: fixed. The name Meriphataud Mountains [S] stood twice at the Cavernous Maw. Mine is taken out; the one mg places from exits.json stays.\n\n"+s[b:]
s=s.replace('r0 of the regeneration','r1 of the regeneration').replace('All 8 labels','All 7 labels of labels.json')
s=s.replace("- The place of the Cavernous Maw is set by hand in the data and not exact; its name stands by that point.\n","")
s=s.replace('and the other seven labels','and all seven labels')
open(p,'w').write(s)

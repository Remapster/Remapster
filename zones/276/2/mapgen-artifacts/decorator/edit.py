import json,re
p='out/decor.svg'; s=open(p).read()
s,n=re.subn(r'<path id="shaft\.outline"[^>]*/>\n','',s); assert n==1; open(p,'w').write(s)
p='out/labels.json'; d=json.load(open(p))
t,c=d['labels']
t.pop('arrow'); t['anchor']['map']=[1205,1064]; t['label']['offset']=[-97,97]
t['leader']={"attach":"right","shape":"straight","start":"dot"}
t['note']="brief: table of exits, Ra'Kaznar Turris (277) at (1140, 1072), no zone line (E-04). Below the square of the shaft, with a leader to the corridor's floor and no arrow, by the remark central-shaft-label"
c['type']='door'
c['note']="brief: table of exits, Cirdas Caverns (270) at (1278, 1001), a teleport on the floor of the chamber: small and pale, type door (N-02), no arrow. East of the chamber with a leader, so that it does not read as the name of the chamber in J-7 (F003)"
json.dump(d,open(p,'w'),indent=2,ensure_ascii=False)

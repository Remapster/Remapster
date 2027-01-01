import json
ids=["wall-t8fd25","wall-td1238","wall-t38f47","wall-t89e15","wall-t9d735","wall-t1f6b6"]
h=json.load(open('out/handoff.json'))
for e in h:
    if e['id']=='unreached':
        e['text']=e['text'].replace("the two docks and two ringed jetties in the bay, the lighthouse platform,","the five islets and the shore of the lighthouse island (remark islet-lines-half), the two docks and two ringed jetties in the bay, the lighthouse platform,")
        assert 'islet-lines-half' in e['text']
json.dump(h,open('out/handoff.json','w'),indent=2,ensure_ascii=False)
open('out/handoff.json','a').write('\n')
json.dump([{"id":"F010","reply":"fixed","text":"The outlines of the five islets and of the lighthouse island have data-unreached=\"1\", so their lines have half their opacity. Shapes, places and paper floor are unchanged.","changed":ids}],open('out/replies.json','w'),indent=2)
r=open('out/report.md').read()
r=r.replace("The map is drawn from scratch: streets, piers, the half ring, both river banks, the whole coast, islets, docks and the lighthouse island.","This run changes one thing: the outlines of the five islets and of the lighthouse island have half their opacity. Everything else is the drawing of the run of 2026-12-23.")
r=r.replace("## Remarks\n\n","## Remarks\n\n- **islet-lines-half** and finding F010: done. Six walls have data-unreached=\"1\": "+", ".join(ids)+". Their shapes, places and paper floor are unchanged.\n",1)
r=r.rstrip()+"\n- S-04 says that coast, also where nobody can walk, looks like a natural wall. The remark and F-03 ask for half opacity on the islands, so they have it; the capes and the outer shores keep full strength.\n"
assert 'This run changes' in r and 'Six walls' in r
open('out/report.md','w').write(r)

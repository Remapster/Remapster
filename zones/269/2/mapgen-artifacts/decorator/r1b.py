import json
json.dump([{"id":"F003","reply":"fixed","text":"The name Morimar Basalt Fields stands west of the chamber, type door, on two lines, on bare paper between two horizontal grid lines. No leader, arrow or opening. Offset -95,-2.6: 5 px further from the wall than the place in my handoff, where the text box had no spare room. The label check passes. The name at I-6 stays left out.","changed":["teleport.morimar"]}],open('out/replies.json','w'),indent=2)
p='out/handoff.json'; d=json.load(open(p))
for e in d:
    if e['id']=='no-names':
        e['id']='one-name'; e['text']="The map has one label on purpose, teleport.morimar (F003). The game map prints no name but the title, and the brief has no exit with an id. For the teleport at I-6 see teleport-276-arrival."
    if e['id']=='teleport-265-name':
        e['text']="The teleport to Morimar Basalt Fields (265) has its name since F003, by N-02, though ticket-2026-12-31 says that nothing else needs to change. The chamber stays closed and has no arrow: it is a teleport, not a zone line. Its direction, 'Teleport to', was set by hand in the data."
json.dump(d,open(p,'w'),indent=2,ensure_ascii=False)
p='out/report.md'; s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,a
    s=s.replace(a,b)
r("r0 of the ticket run","r1 of the ticket run")
r("## Remarks\n","## Findings\n\n- F003, fixed: the name \"Morimar Basalt Fields\" (type door, two lines) stands west of the end chamber at E-9, clear of the walls and grid lines.\n\n## Remarks\n")
r("Nothing on the map changed: `decor.svg` and `labels.json` are as they were, both empty.","The label of F003 is the only change to the map. `decor.svg` is as it was, without shapes.")
i=s.index("- Morimar Basalt Fields (265) at"); j=s.index("- Both marks"); s=s[:i]+s[j:]
r("is right about Ra'Kaznar Inner Court.","is right about Ra'Kaznar Inner Court, and the name at E-9 has to go.")
r("A clear place for either name is","A clear place for Ra'Kaznar Inner Court is")
open(p,'w').write(s)

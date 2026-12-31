import re,json
p='out/decor.svg';t=open(p).read()
t,n=re.subn(r'(id="hut-body"[^>]*? d=")[^"]*',r'\1M1019,1064 L1027,1061 L1033,1061 L1040,1064 L1047,1064 L1053,1062 L1059,1062 L1072,1064 L1085,1064 L1094,1065 L1099,1067 L1097,1072 L1073,1076 L1040,1076 L1033,1072 L1021,1071 Z',t);assert n==1
t=t.replace('d="M1079,1065 L1079,1057 L1097,1057 L1097,1067"','d="M1079,1064 L1079,1057 L1097,1057 L1097,1066"')
open(p,'w').write(t)
p='out/handoff.json';h=json.load(open(p))
for i,e in enumerate(h):
    if e['id']=='hut-not-drawn':
        h[i]={"id":"hut-drawn","for":["reviewer"],"applies_to":{"box":[1017,1055,1101,1092]},
        "text":"The hut is drawn for remark hut-on-deck-h8: long front, round tower with its chimney, and the wooden deck at its east end. The remark wants it as on 66/3 and 66/7, but those drawings are not in this sandbox, so the shape comes from this map's texture and 3D view only and was NOT compared with them. Please compare; if they differ, send me the shapes of the hut from one of them. The hut lies over the cliff wall wall-4 on purpose (decor-check names it): it stands on stilts in front of the cliff and hides that piece. The terrace way runs on under the deck, so the deck has no fill; its two short sides are no walls. The small stall below the hut is still not drawn: no remark asks for it."}
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False)
open('out/report.md','w').write('''# Decorator, map 66/9, round r0

One remark was new, hut-on-deck-h8. No findings were open.

## Remarks

- hut-on-deck-h8: drawn, but its comparison with the other maps is open. The hut has its long front, the round tower with the chimney, and the wooden deck at the east end. The drawings of 66/3 and 66/7 are not in my folder, so I could not copy theirs. The shape is traced from this map's texture and 3D view.

## Kept from the last run

- The pool in the room at the north end (I-5), as a pond, and six conifers on the trunks in the two yards.
- No labels: the game map prints only its title, and there are no exits.
- No stairs and no one-way arrows: the slopes are ramps, and ramps lead back up from the ledges.
- The small stall below the hut is not drawn: the game map does not show it and no remark asks for it.

## Unsure of

- Whether the hut looks the same as on 66/3 and 66/7. Someone who can see all three maps has to compare them.
- The deck's two short sides cross the terrace way. People walk under the deck, so it has no fill, but the lines could be taken for a barrier.
- The hut covers a piece of the cliff wall, on purpose. decor-check names it.
- Four of the six conifers pass over a piece of ledge.
''')

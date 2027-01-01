import json
h=[e for e in json.load(open('out/handoff.json')) if e['id']!='pits-no-water']
for e in h:
    if e['id']=='no-names':
        e['id']='one-name'
        e['text']="The game map prints no place names besides its title. The only label is Qufim Island, for the teleport at the undulating confluence, which mg placed; it moved 4 px west, off tree-12. The area names in the drawing (North glade and so on) are working names, not names from the game."
    if e['id']=='trees': e['text']=e['text'].replace('cover the south pit','cover the south ponds')
h.append({"id":"ponds","for":["reviewer"],"applies_to":{"box":[646,960,1210,1363]},"text":"Remark hollows-with-water: the four hollows with a root across them are ponds, no pits. All eight halves (pond-32 to pond-39) are filled with rm-f-pond, on the cartographer's closed lines, which are their edge; the root between two halves stays floor. The three small ponds pond-40, pond-41 and pond-42 are filled the same way, by W-12 and the cartographer's handoff small-ponds. Neither the game map nor the 3D view shows this water; the floor data has it. This takes back the older handoff pits-no-water."})
json.dump(h,open('out/handoff.json','w'),indent=2,ensure_ascii=False)

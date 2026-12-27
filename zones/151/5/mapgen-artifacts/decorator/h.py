import json
h=json.load(open('out/handoff.json'))
for e in h:
    if e['id']=='additions-to-game-map':
        e['text']="Not on the game map, added from the texture map: one palm in the south of the garden, the paper-filled trunk of the tower on the island, and two braziers in the east room. The garden has seven real palms; one stencil stands for them on purpose, as at the other trunks the stencil (48 px) would lie over the gallery wall or the pond. Its foot is about 9 px south of the nearest trunk."
json.dump(h,open('out/handoff.json','w'),indent=2)

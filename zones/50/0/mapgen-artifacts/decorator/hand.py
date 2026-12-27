import json
p = 'out/handoff.json'
h = json.load(open(p))
out = []
for e in h:
    if e['id'] == 'serpentking-outside':
        e = {'id': 'serpentking-inside', 'for': ['reviewer'], 'applies_to': {'box': [1030, 1018, 1162, 1158]},
             'text': 'Serpentking Square stands inside its square in two labels, one word above and one below the fountain, as remark decorator:labels-after-sketch asks. The leader of F005 is gone.'}
    elif e['id'] == 'low-gate-leaders':
        e = {'id': 'low-gate-arrows', 'for': ['reviewer'], 'applies_to': {'box': [604, 905, 975, 1270]},
             'text': 'Bhaflau Thickets and Wajaom Woodlands have a bent exit arrow in decor.svg in place of a leader. Each starts on the stairs at the zone marker and crosses the covered ways between the blocks. Meant, by remark decorator:labels-after-sketch.'}
    elif e['id'] == 'ferry-names':
        e['text'] = 'Nashmau stands at the north pier and Mhaura at the south one: the hand-placed ferry markers carry the zones 53 and 249. Both names lie on the water, as remarks decorator:ferry-labels and decorator:labels-after-sketch ask.'
    elif e['id'] == 'colosseum-name-only':
        e['text'] = "The Colosseum is not drawn. Its name, which the game map prints, points into the hall over the low way that leads there; The Pit's points to the end of its low way, under the teahouse floor."
    out.append(e)
out.append({'id': 'names-after-sketch', 'for': ['reviewer'], 'applies_to': {'box': [310, 460, 1965, 1730]},
            'text': "All names but Balrahn Way and Imperial Whitegate stand where remark decorator:labels-after-sketch puts them. Port Ephramad, Port Al Zahbi and Shararat Teahouse on the water, names far from their place without a leader, and Victory Gate turned upright are meant. The dot of Walahra Temple stands in the middle of the ring in its room, so its leader crosses the ring and the room's outline."})
json.dump(out, open(p, 'w'), indent=2, ensure_ascii=False)

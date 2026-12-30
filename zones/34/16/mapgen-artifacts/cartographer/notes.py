import json
p='out/handoff.json';h=json.load(open(p));by={e['id']:e for e in h}
by['tower-shafts']['text']="All five towers: the four corners round the raised platform are light shafts (light-shafts-not-brown), wall-116 to wall-135. Each is a closed line with no floor and, on purpose, no fill and no pit mark: the colour of the land outside shows in it. This replaces the pit marks of F002; the outlines are unchanged. Please lay no fill or tone in them. People cannot fall in: stops.geojson has unseen walls round them. The platform (about 1.4 yalm high), its middle square and the four ramps are walkable and stay floor. In the texture picture the middle square looks open too, but mg view has floor at 1.35 yalm across it. The machine in the middle can be a landmark: centres (1024,576), (512,960), (1536,960), (768,1536), (1280,1536). The four ramps are drawn 1 px wider on each side, so that they stay open between the lines."
e=by['lower-south-hall'];e['text']=e['text'].replace("I found no proof that players can drop down, so no arrow.","stops.geojson has an unseen wall along the whole edge of the balcony, both ways, so nobody drops down and no arrow is needed.")
assert 'unseen wall' in e['text']
h.append({"id":"warp-chamber-plates","for":["editor","reviewer"],"applies_to":{"box":[872,556,908,596]},"text":"The five hexagonal chambers, near (890,576), (512,1094), (1536,826), (902,1536) and (1415,1536): people walk up a ramp to a ring in the middle. The loose plates round the ring lie at other heights, and reachable.geojson has them out of reach, behind unseen walls beside the ramp. They stay plain floor in one hexagon with full lines, as the game map draws them; lines round each plate would fill a chamber of about 35 px. Question for the editor: is that right, or should the plates step back?"})
json.dump(h,open(p,'w'),indent=1,ensure_ascii=False)
p='out/report.md';s=open(p).read()
new="""# Report, 34/16 Grand Palace of Hu'Xzoi

## Run of 2026-12-30, round r0
- light-shafts-not-brown, done: `data-pit` is off all twenty lines, wall-116 to wall-135. Their shapes are unchanged and there is no floor inside. In the preview each opening has the same colour as the land outside, and nothing else on the map changed. A look straight down the north tower's shaft in mg view shows white pillars and bright walls, as the remark says; I did not view the other four.
- This replaces the pit marks that F002 brought in. The outlines from F002 stay.
- Settled: nobody can drop from the south balcony to the hall below. `stops.geojson` has an unseen wall along the whole edge, so the hall stays paler and needs no arrow.
- Unseen walls: all have a line within 3 px, except 22 short ones in the five hexagonal chambers. Those are left out on purpose (warp-chamber-plates in the handoff).
- Floor out of reach: the hall below the balcony is paler already; the plates in the hexagonal chambers stay plain floor, as on the game map. That is a question for the editor.
- Checks: all 27 doors open; lint has the same 10 loose ends and 14 stubs as before; drops lists 14, in the hexagonal chambers, at the tower platforms and machines, and one at the balcony's lip, which has its line 2 yalm off. No line added.

The rest of this file is from the run of 2026-12-27; where it differs, the lines above count.

"""
s=s.split('\n',1)[1].lstrip('\n')
s=s.replace("- Whether players can drop from the balcony to the hall below. I found no proof of it. If they can, the mark from F001 has to come off and a red arrow is needed.\n","")
s=s.replace("First round: no remarks and no findings to answer.\n\n","")
open(p,'w').write(new+s)

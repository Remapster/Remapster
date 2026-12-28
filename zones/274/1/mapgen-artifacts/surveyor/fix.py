import json
p='out/handoff.json';H=json.load(open(p))
N={
"central-shaft":"The middle is an open shaft about 36 map units square; the data has no floor in it. The game map draws its square outline and the four ways that end in it. At the end of each way is a diamond platform at height 140 (mesh me1_elv01), level with the way. The brief's markers map_to_g, map_to_h, map_to_i and map_to_j lie one at each platform, so all four look like lifts and passages to another map: keep the wall open there. Keep the platforms and the outline of the shaft.",
"broken-floor":"Six octagonal chambers have a hole broken in the floor with roots growing out of it: (232, 105), (328, 88), (168, 264), (376, 264), (200, 312) and (360, 328). The brief's markers drop_a to drop_f lie within about 3 map units of them, one each, so people most likely drop through to another map there. The hole is real and must show; the game map does not draw it.",
"no-exits":"The brief's exit table is empty, but its marker 'zone' is at px (1847, 862), about 10 map units outside a gate in the east wall of the east hall, at (451, 216). In 3D the gate stands closed. It is most likely the way out: leave the wall open there, about 4 map units wide. The trim ends at the gate, as the data has no floor behind it. The chambers at the four outer corners and the far west have no marker and no opening I found: dead ends."}
for h in H:
  if h['id'] in N:h['text']=N[h['id']]
  if h['id']=='no-exits':h['id']='east-gate';h['applies_to']={"box":[446,211,452,221]}
json.dump(H,open(p,'w'),indent=1)
p='out/report.md';s=open(p).read()
i=s.index('- The north platform');j=s.index('- The brief finds no sure')
s=s[:i]+"""- The exit table is empty, but a `zone` marker lies just outside the closed gate in the east hall. I take the gate as the exit (`east-gate`).
- The four shaft platforms (`map_to_g` to `map_to_j`) and the six holes in chamber floors (`drop_a` to `drop_f`) read as ways to another map. That comes from the markers' names and places; I have not seen where they lead (`central-shaft`, `broken-floor`).
"""+s[j:]
open(p,'w').write(s)

import json
h=json.load(open('out/handoff.json'))
for x in h:
  if x['id']=='pits-dark-fill': x['text']+=" Each fill reaches the middle of its ledge and wall lines and has an outline in the wall's colour, so no floor shows between them. decor-check reports these fills as lying on the wall: that is on purpose (F002)."
json.dump(h,open('out/handoff.json','w'),indent=1)
n=open('out/notes.md').read()
n=n.replace("- The pits are inset a little from their ledges so the fill does not cover the wall lines.\n","- The pit fills reach the middle of their ledge and wall lines, with an outline in the wall's colour (round 2, F002).\n").replace("round 1\n","rounds 1 and 2\n",1).replace("- No notes or findings to answer.","- No notes. F002 (pale slivers beside the pits) is fixed.")
n+="- `decor-check` lists the four pits as lying on the wall. That comes with the F002 fix.\n"
open('out/notes.md','w').write(n)

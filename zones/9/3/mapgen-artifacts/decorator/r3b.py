import json
c=['lift-'+n+t for n in('north','east','south','west') for t in('','-inner')]
c+=['lift.'+n for n in('north','east','south','west')]+['pit-rim-north','pit-rim-east','pit-rim-south']
json.dump([dict(id='F001',reply='fixed',text='The four lifts are now two squares, 30 and 14 px, without hub and arms. Each has the label Lift (type door) beside its room, without a leader. The three pit-rim squares are gone; the pits keep their own walls.',changed=c)],open('out/replies.json','w'),indent=2)
open('out/notes.md','w').write("""# Map 9/3, round 3

- F001: fixed. The lifts carry the sign and the name that 9/4 uses; the inner squares in the pits are gone.
- Water: the brief lists none, so none is drawn.
- Round hall: nothing added in the shaft.
- Exit label: in row 11, off the grid line, with a shorter arrow.

## Unsure

- Spelling: the game's map prints "Beaucedine Glacier"; exits.json and the brief say "Beaucidine". The label follows the game's map.
- The lift sign and name follow F001; 9/4's own drawing is not in this folder, so they were not compared side by side.
""")

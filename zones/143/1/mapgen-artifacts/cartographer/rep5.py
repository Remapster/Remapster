p='out/report.md'; s=open(p).read()
i=s.index('## This round'); j=s.index('## What I did')
s='''# Report, map 143/1, round r0 (regeneration ticket)

## This round
- heap-fifth-closed: done. The tunnel at the heap of rock at (972,1056) now ends in a rounded wall on each side, at x 966 and x 976, like the four other heaps. The floor between is out.
- The game map leaves a gap there. The remark goes before it: a tester found the heap shut from both sides in the game.
- From the exit, the way to the water hall is now round over G-8 and H-7. The reach check finds the exit, both passages and the lift still joined, and no island.
- The handoff heap-open is gone; heaps-closed now names all five. Nothing else in the drawing changed.

## Earlier
- F001, in the last run: the tunnels at (928,972), (968,992), (992,907) and (1148,992) were closed the same way.

'''+s[j:]
a=s.index('- Whether people get past the heap'); b=s.index('- Whether people can jump')
s=s[:a]+s[b:]
s=s.replace('The drops still listed are the tower, the boulders, low shelves and the part of the exit tunnel that is left out.','The drops still listed were not looked at one by one this round. They include the heaps at (972,1056), (928,972) and (968,992), and the heap of dirt at (1186,927), which the surveyor notes as a heap with floor under it.')
open(p,'w').write(s)

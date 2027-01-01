p='out/report.md'
s=open(p).read()
i=s.index('## Routes'); j=s.index('## What I am unsure of'); k=s.index('## Looked at and left')
head='''# Review r0 of 68/2, Aydeewa Subterrane, regeneration ticket of 2026-12-31

Remark ticket-2026-12-31 is followed. The arrow at the round chamber (K-8) lies across its ledge, with the tail on the east side, and is smaller. The arrow at the way from 68/7 (I-10) was moved 3 px north, made smaller and turned, and its head is clear of the ledge. F005 and F006 are fixed.

F007, the hard-edged tone patches at the tunnel bends, is still so; it is for compose. There are two new findings for the decorator, both low. They are the same two faults at other arrows: a wing on the ledge (H-9, and slightly in I-8), and a tail that starts on the ledge instead of behind it (J-8). These arrows are not new: the last review said that the other five tails start well behind their ledges, and that was wrong for the one in J-8.

With only low findings left, nothing sends the map back.

'''
routes=s[i:j].replace("Clear; ledge-4 and its arrow show that nobody gets back.","Clear; ledge-4 and its arrow show that nobody gets back. Raised the wing of the arrow on the ledge.").replace("Clear; raised the wing of the arrow on the ledge.","Clear; the arrow's head now lies free on the lower floor.").replace("The ledge closes the opening; raised its arrow.","The ledge closes the opening, and its arrow now reads as a way down across it.")
routes=routes.rstrip()+"\n- South-east hall to the northern tunnels: I-8 and J-8. Clear; the two ledges and arrows show that the way goes north only. Raised the tail of the one in J-8 and the wing of the one in I-8.\n\n"
uns='''## What I am unsure of

- **The ledge at (1431, 988)**, between the round chamber and the north-east hall. The height map drops 1.9 yalm there at once, which speaks for the ledge, and the game map draws the two apart. As far as I can see nobody tried it in the game.
- **Whether the three other arrows are worth a run of their own.** They read right at the usual size, and the faults show only close up. The ticket did not name them, so that is for the editors.
- **How those arrows are best turned.** The turns I name follow the run of the ledges; I did not try them.

'''
open(p,'w').write(head+routes+uns+s[k:])

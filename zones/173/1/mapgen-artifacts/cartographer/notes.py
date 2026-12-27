import json
p='out/handoff.json'; h=json.load(open(p))
for x in h:
    if x['id']=='west-pits':
        x['applies_to']={"box":[165,1152,210,1258]}
        x['text']=("Two pits in the cavern floor with a natural rock bridge between them (style guide W-12, which names them). "
        "ledge-2 (north) and ledge-3 (south) are closed lines with data-pit, not data-hole as the ticket says: 3D views of the whole zone show a closed gully about 8 yalms down with dark ends and no way on. "
        "compose fills them: take out your own fills, edges and red arrows there and add none. "
        "Both open into the cavern wall, so the pit's line is the wall there, and wall-te35af, wall-10, wall-tf4e81 and wall-11 end on it.")
json.dump(h,open(p,'w'),indent=1)
open('out/report.md','a').write("""
# Regeneration ticket #350

- The two west pits are the only holes or pits on this map. Each is now one closed line, along the cavern wall too; the cavern wall's own line stops at the pit on both sides, so no line is there twice.
- They carry data-pit="1", not the data-hole="1" of the ticket. The style guide goes first, and W-12 names these two pits. In 3D views of the whole zone both open into one closed gully about 8 yalms down, with dark ends and no way on.
- The south rim of the south pit moved up to 4 px south, to where the 3D view shows it.
- Everything else is as it was.

Unsure: how far the north pit runs in under the cavern wall. Its line stays on the wall, about 10 px north of the rim the surveyor read, so that no strip of floor is left between them.
""")

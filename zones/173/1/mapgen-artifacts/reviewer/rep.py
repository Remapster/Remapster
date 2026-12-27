p='out/report.md'; s=open(p).read()
i=s.index('- **data-pit instead'); j=s.index("- **The pools' colour**")
s=s[:i]+"""- **data-pit instead of data-hole**: the ticket asks for `data-hole`. W-12 is newer and names two pits of this tunnel's main hall, so `data-pit` is right by the guide. In 3D the two openings lead into one dark gully under the strip of floor between them, and I saw no way on from it. I looked from two places only, and no walkable-floor data covers the spot in this folder.
- **The pits' outlines**: they lie west of x 256, where this map has no height or texture picture. Their shapes and places agree with the 3D view from above and with the game map; this is by eye, not measured.
"""+s[j:]
open(p,'w').write(s)

p='out/report.md';s=open(p).read()
s=s.replace("- UNSURE\n","""- Large skeletons lie on the ground in the dead ends at E-5 and K-5. The game map does not show them and there is no stencil for them, so they are not drawn. An editor may want them as landmarks.
- decor-check lists 15 places where the light bands of the channel lie on its ledges. The bands are the original's and unchanged, and the preview reads well there, so they stay.
""")
open(p,'w').write(s)

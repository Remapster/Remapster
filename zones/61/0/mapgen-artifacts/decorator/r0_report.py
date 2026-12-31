import json
r=open('out/report.md').read()
i=r.index('## Round r1')
new='''# Decorator, map 61/0 (Mount Zhayolm)

## This run, round r0 (regeneration ticket)

Remarks:

- covered-way-arrow-c7, done: a red one-way arrow at (437, 911), pointing west, K 0.3. The west slope of the mountain Vozold now ends above the way, at (443, 902).
- covered-way-arrow-j8, done: a red one-way arrow at (1290, 978), turned by 10 degrees, K 0.3.
- lebros-cavern-name, done: "Lebros Cavern", type region, one line, middle at (1488, 592), no arrow and no leader.

The ticket, exits with a map number (all are Halvung):

- z1p8 (west islet): up and right, between two grid lines. Its arrow is short and slanted. It no longer lies on the number of z1pe.
- z1pe and z1pg: 7 px left; the arrow of z1pg is 7 px further left too.
- z1p4: 49 px right, clear of z1p8. Its arrow is unchanged.
- z1p6: 8 px up, off the grid line.
- z1pc: 30 px right and 13 px down, off the grid line. Its arrow is slanted.
- z1pa: up to the land west of the volcano, as the name touched the volcano.
- z1p0 and z1p2 were clear already and stay.

Unsure in this run:

- z1pa stands about 190 px from its exit, with a long arrow. Nearer there is no room for name and number together.
- z1pe, z1p8 and z1p4 stand in a row, with 13 px or a little more between the names.
- E-12 asks for signs where four or more exits lead to one zone. The preview still draws names here, so I placed the names.
- The label z1pe has a field `arrows` with two entries that the preview does not draw. I left it alone.

# From the earlier run

'''
r=new+r[i:]
r=r.replace("- **The covered way at (1488, 658)** fades out like an exit, but the exit list has none there. It has no name.\n","")
r=r.replace("a small circle for the raised block","a small circle for the raised block")
open('out/report.md','w').write(r)

s=open('out/report.md').read()
a=s.index('- compose dashes the sides')
s=s[:a].rstrip()+'\n\n## Round r1\n- F002, fixed: the ways past the south door (floor-4) and the east door (floor-5) are marked as not covered, so their sides are solid like those of the other four. Nothing else changed.\n'
open('out/report.md','w').write(s)

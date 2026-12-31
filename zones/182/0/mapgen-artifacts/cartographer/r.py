p='out/report.md'; s=open(p).read()
s=s.replace("# Walk of Echoes, 182/0, round r0\n\nThere were no remarks and no findings.\n","# Walk of Echoes, 182/0, round r1\n\n## Findings\n\n- F002, fixed: the broken ends of the west flight, the east flight and the north walkway are full lines only between the parapets, and pale across the ledges nobody reaches. Nothing else changed since r0.\n")
assert 'F002' in s
open(p,'w').write(s)

p="out/report.md"; s=open(p).read()
i=s.index("## Routes")
s="""# Review r1 of map 41/0, Dynamis - Qufim

No findings left. F001 is fixed: the name Dynamis - Qufim is gone with its leader and dot, and nothing else in the drawing or the names changed. I looked at the 13 cells at and round that spot; the rest stands as judged in r0.

"""+s[i:]
a=s.index("- The pit to the east field"); b=s.index("- Outpost to the south shore")
s=s[:a]+"- The pit to the east field, by H-7, I-7: open, and since r1 clear of the dot and leader that promised an entrance there (F001).\n"+s[b:]
a=s.index("- The brief lists one exit"); b=s.index("- Sea of Shu'Meyo stands")
s=s[:a]+"- The brief lists one exit, to Qufim Island, at the pit (1008, 940), set by hand and not exact. The decorator gives it no name (exit-in-pit-no-label), as the point lies in the pit's water, on no floor (E-04). I agree with that on this data. If players do leave by it, an editor may want the name Qufim Island there.\n"+s[b:]
open(p,"w").write(s)

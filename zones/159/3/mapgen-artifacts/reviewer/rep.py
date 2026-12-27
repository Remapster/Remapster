p='out/report.md'; s=open(p).read()
s=s.replace("# Review r0, map 159/3\n\nAll 22 cells looked at. No finding for the surveyor, cartographer or decorator; two low ones for compose.","# Review r0 after the zone review, map 159/3\n\nThe 10 cells asked for are looked at. F003 is fixed: the garden is laid floor throughout. F001 and F002 stay open, both low and for compose. Nothing new.")
s+="- **Garden on the other maps**: this folder does not show 159/1 and 159/2, so that the three gardens now match is taken from the text of F003.\n"
open(p,'w').write(s)

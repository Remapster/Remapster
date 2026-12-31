p="out/report.md";s=open(p).read()
def r(a,b):
    global s
    assert a in s,a
    s=s.replace(a,b)
r("The 3D view from the hall at _mbq does not settle it, and the last run saw a wall panel in all three doorways.","The 3D view from the hall at _mbq shows wall right across, with no opening or door leaf to see; the last run saw the same at all three.")
r("down the west stairs to the main hall (G-8, H-8), over","down the west stairs to the north-west corner of the main hall (G-8, H-8), over")
r("From the main hall north to","From the north-east corner of the main hall north to")
r("From the main hall east to","From the south-east corner of the main hall east to")
r("From the main hall south to","From the south-west corner of the main hall south to")
r("\n## Unsure of","- The map shows no way up from the sunken cross to the three corners with these halls: each has only its red arrow down. The original has it the same, and reach lists it as the original's, so it is no finding.\n\n## Unsure of")
open(p,"w").write(s)

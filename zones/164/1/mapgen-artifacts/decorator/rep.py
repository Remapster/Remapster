p='out/report.md';s=open(p).read()
for a,b in (("y 904 to 920 and y 936 to 952; east","y 903 to 919 and y 937 to 953; east"),
("- Each flight is a group of its own. Without that, compose added a line in the middle of the landing at (1056, 928).","- compose fills a gap of 16 px between two flights in line with a line of its own, here on the landing at (1056, 928). So these two flights keep 18 px apart, still within the steps of the texture.")):
    assert a in s; s=s.replace(a,b)
open(p,'w').write(s)

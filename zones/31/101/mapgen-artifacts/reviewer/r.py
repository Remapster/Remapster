p='out/report.md'; s=open(p).read()
s=s.replace("I did not go through each of the others: the tallest lie on cliffs, rock tops and pillars outside the drawn floor.","round the disc and in the east cave the tool finds only a slope of 0.8 yalm at the rim (H-9) and cliffs past the drawn edge. I did not go through each of the rest: the tallest lie on cliffs and rock tops outside the drawn floor.")
s=s.replace("from the disc to the west and north show","from the disc to the west, north, east and south show")
open(p,'w').write(s)

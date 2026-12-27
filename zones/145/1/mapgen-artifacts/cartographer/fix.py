p='out/report.md'; s=open(p).read()
s=s.replace("CHECKS","""- lint: nothing found. doors: nothing shut.
- reach: both exits and all three passages are reached. The only islands are the five huts and the block, closed on purpose.
- drops: not clean. It lists 622 places beside walked floor without a line, the tallest 5.2 yalm. The last run put them down to the shelf, hut posts and feet, and slopes in the passages. I did not go through them again.""")
open(p,'w').write(s)

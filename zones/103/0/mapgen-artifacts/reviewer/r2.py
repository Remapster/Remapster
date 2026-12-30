import re
p='out/report.md'; s=open(p).read()
s=re.sub(r"- \*\*The palm group's place\.\*\*.*\n","- **The palm group's place.** Its middle stands about 75 px east of where the game map has it. There is no room west of the road or in its bend; a few px nearer would be possible, but not worth a finding.\n",s)
open(p,'w').write(s)

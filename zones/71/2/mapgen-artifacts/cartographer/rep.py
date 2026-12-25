p='out/report.md';s=open(p).read()
s=s.replace("- It reports islands:","- It reports 16 slivers: the 3 px of stone border beside the sand in the gate ways. They are the border's true width.\n- It reports islands:",1)
open(p,'w').write(s)

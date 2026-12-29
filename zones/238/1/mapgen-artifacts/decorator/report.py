p='out/report.md'; s=open(p).read()
a='A run for a regeneration ticket. No open findings; two remarks, both done. Nothing else in the decor was changed.'
assert a in s
s=s.replace(a,'A run for a regeneration ticket. No open findings; two remarks, both already done in the files of the last run. Checked again: every label against the numbers in the remark by script, then the whole map in a new preview beside the game map. Nothing in decor.svg or labels.json was changed.')
open(p,'w').write(s)

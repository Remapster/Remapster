s=open('out/report.md').read()
i=s.index('- The drops check')
s=s[:i]+'''- The drops check still lists places with no line. In the street trim I read every one beside walked floor: by their position they are shop fronts, planters, kerbs just over 1 yalm, lamps, and the cut-away parts of the auction house. In the upper-shops trim I read only the tallest.
'''
open('out/report.md','w').write(s)

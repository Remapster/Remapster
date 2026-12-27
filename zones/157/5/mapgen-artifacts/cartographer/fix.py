s=open("scratch/build.py").read()
s=s.replace('t(east1)+" "+scurve+" "+core+" L1271,832 L1271,845 "+t(east2)','t(east1)+" "+rim+" "+t(east2)')
i=s.index('[ctx("M1216,777'); j=s.index('W("M1216,777 "+rim)')
s=s[:i]+'['+s[j:]
open("scratch/build.py","w").write(s)

s=open('scratch/build.py').read()
def r(a,b):
    global s
    assert a in s,a
    s=s.replace(a,b)
r("L1011,979 Q1009,989 999,990 Q991,991 990,999 Q989,1009 979,1011 L968,1011'","L1008,978 Q1007,989 998,990 Q990,990 990,998 Q989,1007 978,1008 L969,1007'")
r("ledge='M1011,968 '+edge+' L969,1007 L966","ledge='M1007,969 '+edge+' L966")
r("L1005,966 L1007,969 Z'","L1005,966 Z'")
r("'M1011,968 '+edge","'M1007,969 '+edge")
r("L1064,984 L1067,986 L1060,989","L1064,984 L1066,986 L1060,989")
a=s.index("G[h].append(['walls','L','M1067"); b=s.index("# traced ids")
s=s[:a]+"G[h].append(['walls','L','M1016,967 L1016,1005 A20.6,20.6 0 1 0 1032,1005 L1032,981 Q1039,982 1044,988 Q1052,993 1060,989 L1066,986'])\n"+s[b:]
open('scratch/build.py','w').write(s)

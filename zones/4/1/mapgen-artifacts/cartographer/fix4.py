import json
s=open('scratch/build.py').read()
i=s.index("pier=P('");j=s.index('\n',i)
s=s[:i]+"pier=P('1054,887 1056,890 1060,890 1060,895 1048,895 1048,890 1030,890 1030,908 1048,908 1048,902 1060,902 1060,906 1068,906 1068,891 1071,890 1073,887')"+s[j:]
for a,b in [("1037,892 1045,892 1045,900 1037,900","1036,896 1042,896 1042,902 1036,902"),("we='rm-s-water_edge'","we='rm-s-wall_built'"),("pier.index((1061,906))","pier.index((1060,906))")]:
    assert a in s,a
    s=s.replace(a,b)
open('scratch/build.py','w').write(s)

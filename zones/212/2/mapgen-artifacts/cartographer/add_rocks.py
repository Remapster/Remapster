import re,subprocess,json
out=subprocess.run(['python3','-c','0'])
R={ # area: outlines from rock_outline.py
'southwest-cave':["649,1129 645,1132 641,1133 636,1131 636,1126 639,1123 643,1122 647,1124"],
'northwest-cave':["807,1060 802,1063 798,1064 793,1062 792,1057 796,1053 800,1052 804,1055","803,982 801,985 797,987 792,985 792,979 795,976 799,974 805,976","749,895 747,899 742,901 738,898 739,893 741,890 745,888 749,891"],
'north-cave':["935,799 932,802 927,803 922,802 923,796 925,793 930,791 935,793","936,739 933,743 928,743 924,741 922,736 925,732 930,732 934,735","984,801 979,804 976,805 971,803 970,798 974,795 978,795 982,796"],
'east-middle-cave':["1062,1055 1060,1058 1055,1059 1050,1058 1051,1052 1054,1049 1058,1047 1063,1049","1105,1054 1101,1057 1097,1058 1092,1056 1091,1051 1095,1048 1099,1047 1103,1049"],
'northeast-cave':["1318,863 1316,866 1311,867 1306,866 1307,860 1309,857 1314,854 1318,858","1203,814 1198,817 1194,817 1190,816 1189,811 1192,808 1197,806 1200,809"],
'low-east-cave':["1405,992 1403,996 1398,998 1394,994 1394,989 1396,985 1401,984 1404,987","1314,1060 1310,1063 1306,1064 1301,1062 1299,1057 1304,1054 1308,1053 1312,1055","1391,1036 1388,1040 1383,1040 1380,1038 1378,1034 1381,1030 1385,1030 1389,1032"]}
s=open('out/drawing.svg').read()
assert 'wall-15' not in s
area=lambda p:sum(a[0]*b[1]-b[0]*a[1] for a,b in zip(p,p[1:]+p[:1]))
m=re.search(r'(id="floor-1"[^>]* d=")([^"]*)"',s);d=m[2]
print('subpaths',d.count('M'))
outer=[tuple(map(int,x.split(','))) for x in re.findall(r'\d+,\d+',d.split('Z')[0])]
sg=area(outer);n=15;holes=''
for g,L in R.items():
    new=''
    for r in L:
        p=[tuple(map(int,x.split(','))) for x in r.split()]
        path='M'+' L'.join('%d,%d'%q for q in p)+' Z'
        if area(p)*sg>0:p=p[::-1]
        holes+=' M'+' L'.join('%d,%d'%q for q in p)+' Z'
        new+=f'<path id="wall-{n}" class="rm-s-wall" data-layer="walls" d="{path}"/>\n';n+=1
    s,k=re.subn(r'(<g id="%s".*?)(</g>)'%g,lambda x:x[1]+new+x[2],s,count=1,flags=re.S);assert k==1
s=s.replace(m[0],m[1]+d+holes+'"')
open('out/drawing.svg','w').write(s);print('last id',n-1)

p='out/drawing.svg'; s=open(p).read()
L=lambda i,d,l='walls': f'<path id="{i}" data-layer="{l}" class="rm-s-wall" d="{d}"/>\n'
camp=(L('ledge-71','M943,914 L946,918 L947,925 L945,930 L942,935 L939,937 L937,942 L931,947 L926,945')
+L('ledge-72','M916,976 L919,973 L925,973 L932,976')
+L('ledge-73.1','M938,982 L942,983 L947,990')
+L('ledge-73.2','M947,990 L945,997','walls-hidden')
+L('ledge-73.3','M945,997 L938,1003 L937,1010 L931,1015 L927,1023')
+L('ledge-74.1','M1046,982 L1049,977 L1054,973')
+L('ledge-74.2','M1054,973 L1061,977','walls-hidden')
+L('ledge-74.3','M1061,977 L1068,982 L1074,985 L1078,989 L1086,992.4')
+L('ledge-75','M1040,988 L1037,992 L1037,1000 L1041,1005'))
assert 'ledge-71' not in s
a='<path id="floor-12"'; assert s.count(a)==1
s=s.replace(a,camp+a)
i=s.index('id="wall-17"'); j=s.index('\n',i)+1
s=s[:j]+L('ledge-76','M1173,1171.6 L1175,1177 L1175,1183 L1177,1187')+s[j:]
open(p,'w').write(s)

s=open('scratch/build.py').read()
s=s.replace("w(N,'wall-t0ea26',mid[:2]+k); w(N,'wall-tef456',[(1236,722)]+M(mid[1:2]+k))\nw(H,'wall-tcf15d',k+mid[2:]); w(H,'wall-tf9ecc',M(k+mid[2:]))","w(N,'wall-t0ea26',mid); w(N,'wall-tef456',[(1236,722)]+M(mid[1:]))")
s=s.replace("1222,712 1212,692 1210,667 1197,654 1202,637 1207,612 1224,584 1247,581 1277,589 1312,586 1332,597","1216,695 1210,670 1197,655 1209,617 1203,607 1210,593 1236,581 1260,584 1287,593 1312,587 1325,592")
open('scratch/build.py','w').write(s)

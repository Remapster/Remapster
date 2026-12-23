s=open('scratch/build.py').read()
for a,b in (("[0,54]","[0,55]"),("'offset']=[0,56]","'offset']=[22,68]"),("[0,56]","[22,68]"),
 ("[1024,1043],[0,0]","[1020,1042],[0,0]"),("'Upper Auction House'","'Upper\\nAuction House'"),
 ("\"Embassy of San d'Oria\"","\"Embassy of\\nSan d'Oria\""),("at(A,641,896)","at(A,590,896)"),
 ("[1036.8,1258.5],612,1536,'right',[680,1536]","[1018,1256],572,1536,'right',[615,1536]")):
    s=s.replace(a,b)
open('scratch/build.py','w').write(s)

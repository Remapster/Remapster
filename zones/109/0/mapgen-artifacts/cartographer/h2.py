def r(f,*ps):
    s=open(f).read()
    for a,b in ps:
        assert a in s,a
        s=s.replace(a,b)
    open(f,'w').write(s)
r('scratch/h.py',
("the 3D views show no way in on the sides looked at.","it has a door on its northwest side, but the data has no floor inside and no room there, so nobody enters it (R-02)."),
("those over 5 yalms that were looked at are tree crowns, and others are the smaller mounds.","the long ones, 9 yalms and more, are tree crowns, the stones of tile-gap-stones, bank tops and the ways past the zone lines; the shorter ones were not looked at one by one."),
("- The house has no door in the views I took; I did not look at every side of it closely.","- The house has a door on its northwest side. The data has no floor inside and lists no room, so I drew it closed."),
)

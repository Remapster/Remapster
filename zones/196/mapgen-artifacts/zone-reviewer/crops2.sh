cr(){ ./xi crop 196 "$@" | grep '  sheet$' ; }
cr 16 690,930 800,1030 --zoom 8 --maps map,texture,height,gamemap
cr 17 900,840 1090,1010 --zoom 6 --maps map,texture,height,walkable
cr 15 1110,720 1270,880 --zoom 6 --maps map,texture,height,gamemap
cr 16 1140,1090 1240,1230 --zoom 7 --maps map,texture,height,gamemap
cr 16 700,770 1240,1240 --zoom 3 --maps map,texture,gamemap
cr 1 700,880 1330,960 --zoom 4 --maps map,gamemap,texture
cr 1 860,1080 1240,1440 --zoom 4 --maps map,gamemap,walkable

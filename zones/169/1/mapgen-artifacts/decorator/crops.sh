cr(){ ./xi crop 169 1 "$@" | tail -1; }
T=texture-overlay:canal,height-overlay:canal
cr 1160,760 1210,860 --zoom 8 --maps $T --ruler
cr 970,890 1020,960 --zoom 8 --maps $T --ruler
cr 910,1020 960,1100 --zoom 8 --maps $T --ruler
cr 1030,1170 1090,1225 --zoom 8 --maps $T --ruler
cr 1220,1080 1280,1140 --zoom 8 --maps $T --ruler
cr 705,1040 830,1200 --zoom 6 --maps $T --ruler --filter dark
cr 640,560 960,780 --zoom 4 --maps texture:canal,height:canal --ruler
cr 720,960 880,1070 --zoom 5 --maps texture:canal,height:canal --ruler
cr 780,1160 890,1200 --zoom 8 --maps texture:canal,height:canal --ruler
cr 960,760 1140,960 --zoom 5 --maps texture:canal,height:canal,water --filter dark --ruler

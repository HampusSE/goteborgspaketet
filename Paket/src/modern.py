"""Göteborgs silhuett. Lokala koordinater i meter. Alla ytor är konstruerade här."""
def goteborg_skyline():
    import math as m
    from random import Random
    rng=Random(1989)
    # Samla upprepade delar per kulör och byggnadsdel för snabb redigering.
    groups={}
    def skin(tag,col,points):
        v,f=groups.setdefault((tag,col),([],[]))
        i=len(v)
        v.extend(points)
        f.append((i,i+1,i+2,i+3))
    def solid(tag,col,points):
        if tag in {"Körfältslinje","Kantlinje"}:
            skin(tag,col,[points[i] for i in (0,1,5,4)])
            return
        v,f=groups.setdefault((tag,col),([],[]))
        i=len(v)
        v.extend(points)
        f.extend(tuple(i+j for j in q) for q in (
            (3,2,1,0),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)))
    def panel(tag,col,x,y,z,w,d,h,a=0,cx=0,cy=0):
        c,s=m.cos(a),m.sin(a)
        corners=[(cx+u*c-v*s,cy+u*s+v*c,k)
            for k in (z-h/2,z+h/2)
            for u,v in ((x-w/2,y-d/2),(x+w/2,y-d/2),(x+w/2,y+d/2),(x-w/2,y+d/2))]
        # Enkelsidiga fasadskikt. Glasyta och profiler vänder ut från byggnaden.
        if low and tag in {'Fönsterpost K','Handledare','Kronans galler','Bröstning'}:return
        if low and tag in {'Betonglameller','Hörnprofil'}:
            skin(tag,col,[corners[i] for i in (0,1,5,4)])
            return
        if tag in {"Fasadglas","Fönsterpost K","Bröstning","Skugglinje","Balkongglas","Handledare","Kronans galler"}:
            skin(tag,col,[corners[i] for i in (0,1,5,4)])
        elif tag in {"Betonglameller","Hörnprofil"}:
            for ids in ((0,1,5,4),(1,2,6,5),(3,0,4,7)):
                skin(tag,col,[corners[i] for i in ids])
        elif tag in {"Fönster","Fönsterpost","Panelskarv","Trapphus","Spröjs"}:
            if abs(y)>11.5 or tag in {"Trapphus","Spröjs"}:
                ids=(0,1,5,4) if y<0 else (2,3,7,6)
            else:
                ids=(3,0,4,7) if x<0 else (1,2,6,5)
            skin(tag,col,[corners[i] for i in ids])
        else:
            solid(tag,col,corners)
    def flush():
        for (tag,col),(v,f) in groups.items():
            mesh(tag,v,f,col)
        groups.clear()
    def beam(tag,col,p,q,w,h):
        a,b=Vector(p),Vector(q)
        direction=(b-a).normalized()
        across=direction.cross(Vector((0,0,1)) if abs(direction.z)<0.98 else Vector((1,0,0))).normalized()*w/2
        up=direction.cross(across).normalized()*h/2
        solid(tag,col,[tuple(o+across*i+up*j) for o in (a,b) for i,j in ((-1,-1),(1,-1),(1,1),(-1,1))])
    tau=2*m.pi
    sides=[i*tau/4 for i in range(4)]
    signs=(-1,1)
    start("Karlatornet")
    glass=['#465B68','#495E6B','#4E626F','#536975','#4A5E6A','#495C69','#53646F']
    pearl,shadow,alum,steel='#CCCBC4','#263642','#A7B2B4','#384954'
    panel("Kärna",shadow,0,0,119,26,26,238)
    # Bottendelen har högre entréplan. Utsiktsplanet börjar vid 220 m.
    levels=[0]+[5.6+i*3.2 for i in range(68)]+[224,228,232,236,240,246]
    for j,(z,t) in enumerate(zip(levels,levels[1:])):
        h=t-z
        mid=z+h/2
        progress=max(0,min(1,(j-37)/20))
        waist=m.sin(progress*m.pi)
        a=0.0
        half=15.85
        gap=1.57
        span=half-gap
        # Fyra självständiga hörn. Mittnischerna är lodräta också i midjan.
        # Skär varje vriden kvadrat mot sin egen kvadrant innan fasaden
        # delas upp i ljusa betongfält och mörka speglande glasremsor.
        if 0<progress<1:
            turn=progress*tau/4
            ct,st=m.cos(turn),m.sin(turn)
            u=(half+gap)/2
            r=span/2-.76*waist
            loop=[(u+ct*x-st*y,-u+st*x+ct*y) for x,y in ((-r,-r),(r,-r),(r,r),(-r,r))]
            for axis,sign in ((0,1),(1,-1)):
                clipped=[]
                for A,B in zip(loop,loop[1:]+loop[:1]):
                    da=sign*A[axis]-gap
                    db=sign*B[axis]-gap
                    if da>=0:clipped.append(A)
                    if da*db<0:
                        v=da/(da-db)
                        clipped.append(tuple(a+(b-a)*v for a,b in zip(A,B)))
                loop=clipped
            for phi in sides:
                panel("Balkong",pearl,0,-13.68,z+.165,3.14,2.1,.33,phi)
                panel("Balkongglas","#334653",0,-14.62,z+.86,3.1,.09,1.08,phi)
                panel("Handledare",alum,0,-14.68,z+1.43,3.1,.11,.08,phi)
                points=[(x*m.cos(phi)-y*m.sin(phi),x*m.sin(phi)+y*m.cos(phi)) for x,y in loop]
                n=len(points)
                mesh("Midjans bjälklag",[(x,y,h0) for h0 in (z,t) for x,y in points],
                     [tuple(reversed(range(n))),tuple(range(n,n*2))],shadow)
                for k,((x,y),(xx,yy)) in enumerate(zip(points,points[1:]+points[:1])):
                    dx,dy=xx-x,yy-y
                    length=m.hypot(dx,dy)
                    if length<.001: continue
                    def strip(tag,col,start,end,bot,up,off):
                        def p(j,zz):return x+dx*j+dy*off/length,y+dy*j-dx*off/length,zz
                        skin(tag,col,[p(start,bot),p(end,bot),p(end,up),p(start,up)])
                    strip("Fasadglas",shadow,0,1,z,t,0)
                    if min(abs(dx),abs(dy))<.0001:continue
                    N=max(1,round(length/2.09))
                    for f in range(N):
                        strip("Betonglameller",pearl if f%2 else '#B6B5AC',(f+.015)/N,(f+.703)/N,z+.34,t-.18,.032)
                        strip("Fasadglas",rng.choice(glass),(f+.705)/N,(f+.999)/N,z+.36,t-.19,.021)
                    if not low:beam("Horisontalprofil",steel,(x,y,z+.23),(xx,yy,z+.23),.24,.39)
            continue
        for sign in signs:
            for other in signs:
                panel("Bjälklag",alum,sign*(half+gap)/2,other*(half+gap)/2,z+.14,span+.18,span+.18,.28,a)
                if j==73:
                    panel("Tak",steel,sign*(half+gap)/2,other*(half+gap)/2,t-.32,span-.1,span-.1,.22,a)
        for side in sides:
            phi=side+a
            def slab(tag,col,x,y,height,w,d,thick):
                panel(tag,col,x,-y,height,w,d,thick,phi)
            slab("Nisch",shadow,0,half-2,mid,3.3,1.9,h)
            if j<66:
                slab("Balkong",pearl,0,half-.83,z+.15,3.14,1.68,.3)
                slab("Balkongglas",'#43606D',0,half-.12,z+.78,3.08,.085,1.02)
                slab("Handledare",steel,0,half-.12,z+1.31,3.14,.11,.08)
            for sign in signs:
                slab("Smyg",steel,sign*gap,half-1.48,mid,.13,2.95,h)
                step=span/7
                for i in range(7):
                    x=sign*(gap+step*(i+.5))
                    shade=rng.choice(glass if j>1 else glass[:3])
                    slab("Fasadglas",shade,x,half-.093,mid,step,.17,h)
                    width=(.71 if i%2 else 1.31) if j<67 else (.38 if i%2 else 1.05)
                    if j==0: width=.22
                    slab("Betonglameller",pearl if i%2==0 else alum,x-sign*(step-width)/2,half+.045,mid,width,.22,h-.02)
                    slab("Fönsterpost K",steel,x+sign*.68,half+.022,mid,.055,.07,h-.02)
                slab("Hörnprofil",alum,sign*(half-.07),half+.06,mid,.18,.18,h-.02)
                slab("Bröstning",steel,sign*(half+gap)/2,half+.012,z+.22,span,.045,.36)
                slab("Skugglinje",shadow,sign*(half+gap)/2,half+.17,z+.14,span+.1,.12,.065+.21*waist)
        if j in (20,36,57): flush()
    for side in sides:
        for i in range(13):
            panel("Kronans galler",alum,0,-13.02,237+i*.22,3.05,.34,.09,side+0.0)
    panel("Glasbox",'#8FB7C3',5,-16.97,221.75,3.5,2.45,3.1,0)
    for k in (220.2,223.3):
        panel("Glasboxram",pearl,5,-16.97,k,3.65,2.55,.14,0)
    for k in (3.3,5,6.7):
        panel("Glasboxram",steel,k,-18.2,221.75,.075,.08,3.1,0)
    panel("Entréskärm",shadow,0,-17.4,4.42,11,5,.25)
    panel("Entré",alum,0,-15,2,4.8,1.8,4,0)
    for i in range(-2,3):
        panel("Entréglas",glass[2],i*.91,-15.95,1.97,.83,.09,3.8,0)
    flush()

    # Fyra takterrasser med glasbröstningar och indragna teknikrum.
    for i in signs:
        for j in signs:
            x,y=i*8.64,j*8.64
            panel("Takbrunn",shadow,x,y,245.82,8.2,6.4,.16,0)
            for k in range(10):
                panel("Ventilationsgaller",alum,x-3.54+.785*k,y,245.95,.15,6.1,.09,0)
            for side in signs:
                panel("Taklist",pearl,x+side*6.92,y,245.926,.17,14.04,.145,0)
                panel("Taklist",pearl,x,y+side*6.92,245.926,13.71,.17,.145,0)
    # Utsiktsbox med utskjutande glasgolv och sidoprofiler.
    for i in signs:
        panel("Boxens hörn",alum,5+i*1.76,-17.01,221.75,.081,2.4,.12,0)
        for z in (220.16,223.31):
            panel("Fäste",steel,5+i*1.48,-16.93,z,.13,2.77,.25,0)
    # Entréplanets pelargång och entréskylt.
    for i in signs:
        for x in (4.38,5.06):
            panel("Entrépelare",alum,i*x,-18.68,2.19,.25,.25,4.38,0)
        panel("Ljuslist",pearl,i*3.25,-19.8,4.27,3.98,.095,.113,0)
    panel("Entréfris",steel,0,-19.96,4.67,10.96,.28,1.15,0)
    label("KARLATORNET",(0,-20.15,4.67),.87,"#F6E8CA",(m.pi/2,0,0))
    for j in range(5):
        panel("Dörrhandtag",alum,(j-2)*.91+.28,-16.077,1.63,.045,.089,.83,0)
    flush()

    start("Läppstiftet")
    rose,deep,cream,silver,navy='#E42029','#BB1320','#E4E4DF','#C4C8CB','#18304B'
    sea=['#253B58','#303E59','#3B5070','#355573','#385773','#304966']
    # Röda och vita kassettband runt de två huvudvolymerna. Mot älven
    # öppnar sig en smal vertikal skarv som breddas först vid takfallet.
    panel("Mittskepp",navy,0,.03,26.99,9.4,21.5,53.98)
    for j in range(15):
        for s in signs:
            panel("Trapphus",sea[3],0,s*10.79,1.8+j*3.6,4.2,.17,3.28)
            panel("Fasadbleck",silver,0,s*10.93,3.43+j*3.6,3.88,.21,.17)
            for i in range(-1,2):
                panel("Spröjs",silver,1.11*i,s*10.92,1.81+j*3.6,.094,.07,3.32)
    for s in signs:
        x0=s*10.4
        w=16.95
        for j in range(20):
            bottom=j*3.6
            red=j in (5,6,7,13,14,15,16,17,18,19)
            color=rose if red else (cream if j>1 else navy)
            def limit(z):
                return max(-11.5,min(9.8,-11.5+(z-54)*1.084))
            def outer(z):
                return 18.875-max(0,z-54)*.28
            def inner(z):
                return 1.925+max(0,z-54)*.157
            def bounds(z):
                return sorted((s*inner(z),s*outer(z)))
            def course(za,zb,col,tag,rim=0):
                p=[]
                for h in (za,zb):
                    l,r=bounds(h)
                    p.extend([(l-rim,limit(h)-rim,h),(r+rim,limit(h)-rim,h),(r+rim,11.5+rim,h),(l-rim,11.5+rim,h)])
                solid(tag,col,p)
            course(bottom,bottom+1.62,color,"Emaljplåt",.052)
            course(bottom+1.62,bottom+3.26,rng.choice(sea),"Fönsterband")
            course(bottom+3.26,bottom+3.6,color,"Plåtband",.056)
            course(bottom+.32,bottom+.67,navy if red else '#637387',"Skuggfönster",.07)
            course(bottom+.05,bottom+.12,silver,"Bleck",.085)
            course(bottom+1.56,bottom+1.62,silver,"Glaslistverk",.079)
            for sign in signs:
                if j<15:
                    for i in range(10):
                        xx=x0+w*((i+.5)/10-.5)
                        panel("Fönster",rng.choice(sea),xx,sign*11.54,bottom+2.42,w/10-.08,.095,1.54)
                        if not red and j>1 and i%3==1:
                            panel("Kassett",cream,xx,sign*11.62,bottom+2.42,.51,.15,1.61)
                        if not low:
                            panel("Spröjs",silver,xx-w/20,sign*11.59,bottom+1.79,.038,.071,3.56)
                            if i in (0,4,8):
                                panel("Spröjs",silver,xx-w/20+.25,sign*11.598,bottom+1.79,.033,.071,3.56)
                if j<15:
                    for i in range(14):
                        yy=23*((i+.5)/14-.5)
                        panel("Fönster",rng.choice(sea),x0+sign*(w/2+.033),yy,bottom+2.43,.08,23/14-.06,1.54)
                        if not low: panel("Fönsterpost",silver,x0+sign*(w/2+.079),yy-23/28,bottom+1.79,.084,.051,3.57)
        for i in range(7):
            x=s*(1.93+(18.87-1.93)*i/6)
            X=s*(4.75+(13.84-4.75)*i/6)
            beam("Takprofil",deep,(x,-11.62,54),(X,7.89,72),.159,.172)
        for i in range(15):
            yy=-11.41+i*1.52
            h=min(72,54+(yy+11.5)/1.084)
            beam("Stålprofil",silver,(s*18.964,yy,54),(s*(outer(h)+.09),yy,h),.059,.064)
        panel("Takavslut",rose,s*9.29,9.752,72.11,9.37,3.82,.22)
        panel("Takgaller",navy,s*9.29,9.752,72.25,8.64,3.03,.12)
    # Två ventilationsstammar, parställda glasade utsiktsrum och den
    # asymmetriska överbyggnaden som ger toppen dess marina karaktär.
    panel("Övre maskinrum",cream,0,4.12,62.35,9.73,15.2,17.4)
    panel("Vit mellanbyggnad",cream,0,-6.61,56.31,5.4,7.36,4.86)
    for k in range(2):
        panel("Trapphus",navy,0,-10.39,55.33+1.79*k,4.28,.19,.77)
    for z in (59.5,62.15,65.48,68.18):
        panel("Maskinrumsglas",sea[2],0,-3.53,z,9.75,.22,1.12)
        for x in (-3.22,-1.61,0,1.61,3.22):
            panel("Spröjs",cream,x,-3.71,z,.14,.08,1.15)
    cyl("Fläktkåpa",(0,-5.24,64.45),2.37,3.93,cream,(m.pi/2,0,0),n=32)
    cyl("Ventilglas",(0,-7.26,64.45),2.03,.22,navy,(m.pi/2,0,0),n=32)
    for s in signs:
        xx=s*2.39
        cyl("Ventilationsstam",(xx,1.19,75.38),2.14,12.4,cream,n=24)
        for z in (72.33,80.34):
            cyl("Kragband",(xx,1.19,z),2.19,.47,navy,n=24)
        for z,r,h,col in [(74.06,3.95,.36,silver),(76.10,3.84,3.72,'#183D56'),(78.05,3.98,.27,silver),(78.46,3.45,.59,navy)]:
            cyl("Utkiksglas",(xx,1.19,z),r,h,col,n=10)
        for j in range(10):
            a=tau*j/10
            panel("Stolpe",silver,3.87,0,76.1,.089,.129,3.73,a,xx,1.19)
            beam("Konsol",silver,(xx+2.14*m.cos(a),1.19+2.14*m.sin(a),73.18),(xx+3.89*m.cos(a),1.19+3.89*m.sin(a),74.03),.15,.17)
        for z,r,h,col in [(81.7,2.38,1.09,cream),(82.87,2.47,1.25,cream),(83.76,2.51,.54,navy),(84.99,2.47,1.92,cream)]:
            cyl("Ventilationshuv",(xx,1.19,z),r,h,col,n=24)
    panel("Luftintag",cream,3.47,1.17,83.96,5.63,4.91,4.08)
    panel("Intagsgaller",navy,3.48,-1.31,83.77,5.67,.086,.51)
    for i in range(4):
        panel("Fals",silver,3.47,-1.31,82.31+i*.986,5.63,.081,.064)
    for j in range(4):
        for i in range(3):
            panel("Sjömarkering",rose if (i+j)%2 else cream,3.12+i*.54,-3.68,70+j*.56,.535,.33,.559)
    panel("Entrétak",rose,0,-11.2,4.39,10.3,8.1,.24)
    panel("Vestibul",navy,0,-10,2.16,7.5,5,4.32)
    for i in range(-2,3):
        panel("Dörrglas",sea[3],i*1.42,-12.56,2,1.29,.12,3.8)
    for x in (-4.2,4.2):
        cyl("Pelare",(x,-14,2.15),.17,4.3,cream,n=12)
    flush()

    # Vädringsgaller mellan tornhalvorna.
    for j in range(10):
        panel("Teknikgaller",navy,0,11.81,67.49+j*.269,8.64,.29,.12)
    panel("Entréfris",deep,0,-15.31,4.57,10.3,.24,1.12)
    label("LILLA BOMMEN 1",(0,-15.48,4.57),.88,cream)
    for i in range(-2,3):
        panel("Handtag",cream,1.42*i+.45,-12.68,1.76,.062,.12,.95)
        panel("Takbalk",navy,1.7*i,-13.68,4.16,.11,3.52,.18)
    for i in signs:
        panel("Entrésockel",silver,i*6.45,-13.36,.34,1.74,2.91,.68)
        panel("Kant",navy,i*6.45,-13.36,.697,1.53,2.74,.048)
    flush()

    start("Älvsborgsbron")
    mint,green,forest='#79BEAB','#55A791','#397768'
    concrete,base,road,mark,wire='#A49684','#7A7166','#434951','#EFEEE3','#33444B'
    span=208.8
    length=466.67
    def deck(x): return 50.55-0.000067*x*x
    def cable(x): return 59+47.7*(x/span)**2
    for s in signs:
        x=span*s
        for side in signs:
            y=side*15.25
            panel("Kassun",base,x,y,1.3,14,9,2.6)
            panel("Sockel",concrete,x,y,4.35,11,7.5,3.5)
            solid("Pylon",concrete,[(x+i*w,y+k*d,z) for z,w,d in ((6.1,4.6,2.75),(107,2.82,1.62))
                 for i,k in ((-1,-1),(1,-1),(1,1),(-1,1))])
            for i in signs:
                beam("Pylonfog",base,(x+i*4.6,y,6.1),(x+i*2.82,y,107),.27,.15)
            panel("Kabelsadel",wire,x,y,107,3.1,1.95,1.4)
            panel("Flyghinderljus",rose,x,y,108.1,.65,.65,.81)
            panel("Ankarblock",concrete,s*397,y,10.5,19,8,21)
            beam("Sidokabel",wire,(x,y,106.7),(s*397,y,19),.54,.54)
        for z,h in ((42,5.75),(103,6.1)):
            panel("Tvärbalk",concrete,x,0,z,5.5,30.5,h)
            panel("Underkant",base,x,0,z-h/2,5.58,30.5,.4)
        for j in range(1,7):
            xx=s*(span+(length-span)*j/6)
            height=deck(xx)-3.5
            for side in signs:
                panel("Brostöd",concrete,xx,side*8,height/2,3,4,height)
                panel("Fundament",base,xx,side*8,1,7.1,8.2,2)
            panel("Stödhuvud",concrete,xx,0,height-.92,4.7,23,2)
    for side in signs:
        # Smala spröt ovanför betongbalken och avvisare längs pylonbaserna.
        x=span*side
        cyl("Antennmast",(x,0,111.19),.16,10.38,wire,n=8)
        for j in range(7):
            panel("Antenn",silver,x,0,107.67+j*1.19,.12,2.74-j*.27,.078)
        for t in signs:
            y=t*15.25
            panel("Avvisare",base,x,y,1.25,22.64,8.62,2.37)
            for k in range(16):
                panel("Avvisarplank",wire,x+(k-7.5)*1.39,y+4.41*t,1.67,.61,.41,3.09)
    for side in signs:
        y=15.25*side
        for j in range(58):
            x=-span+2*span*j/58
            xx=-span+2*span*(j+1)/58
            beam("Huvudkabel",wire,(x,y,cable(x)),(xx,y,cable(xx)),.61,.61)
            beam("Inspektionsvajer",wire,(x,y,cable(x)+1.08),(xx,y,cable(xx)+1.08),.068,.068)
            panel("Vajerfäste",base,x,y,cable(x)+.56,.078,.084,1.14)
            if j and j%2==0:
                panel("Kabelklämma",forest,x,y,cable(x),1,.8,.82)
                for off in (-.22,.22):
                    beam("Hängstag",wire,(x+off,y,cable(x)),(x+off,side*13.8,deck(x)-.85),.12,.12)
                panel("Hängarfäste",green,x,side*13.69,deck(x)-.81,1.1,.84,1)
    # Två trianglar per hängarfack, med verkligt djup även sett från älven.
    for j in range(58):
        x=-span+span*j/29
        xx=x+span/29
        mid=(x+xx)/2
        for side in signs:
            y=side*13.48
            def web(u,z): return (u,y,deck(u)-z)
            beam("Överram",green,web(x,.83),web(xx,.83),.54,.59)
            beam("Underram",green,web(x,5),web(xx,5),.64,.63)
            beam("Diagonal",mint,web(x,.84),web(mid,5),.37,.37)
            beam("Diagonal",mint,web(mid,5),web(xx,.84),.37,.37)
            beam("Vertikal",green,web(mid,5),web(mid,.84),.31,.31)
            beam("Krysstag",forest,web(x,4.99),(xx,0,deck(xx)-4.99),.24,.24)
            panel("Knutplåt",forest,mid,y,deck(mid)-4.81,1.02,.71,.83)
        panel("Tvärförband",green,mid,0,deck(mid)-4.94,.39,27,.43)
        panel("Bärbalk",forest,x,0,deck(x)-1.21,.31,27,1.32)
    for s in signs:
        for j in range(6):
            x=s*(span+(length-span)*j/6)
            xx=s*(span+(length-span)*(j+1)/6)
            for y in (-10,0,10):
                beam("Tillfart",concrete,(x,y,deck(x)-2.13),(xx,y,deck(xx)-2.13),3.7,3)
    # Brobanan följer en svag höjdkurva. Kantlinjerna ligger över asfalten.
    for j in range(64):
        x=-length+2*length*j/64
        xx=x+2*length/64
        def strip(tag,col,y,z,w,h):
            beam(tag,col,(x,y,deck(x)+z),(xx,y,deck(xx)+z),w,h)
        strip("Körbana",road,0,-.335,28.1,.67)
        strip("Mittbarriär",concrete,0,.39,.39,.78)
        for side in signs:
            strip("Gångbana",base,side*12.55,.096,2.94,.192)
            strip("Kantlinje",mark,side*10.88,.022,.15,.035)
            strip("Kantbalk",mint,side*13.88,-.24,.39,.78)
            strip("Räcke",green,side*13.93,1.33,.115,.115)
            strip("Räcke",mint,side*13.93,.77,.081,.082)
            for i in range(4):
                u=x+(xx-x)*i/4
                panel("Räckesstolpe",green,u,side*13.93,deck(u)+.72,.11,.13,1.28)
            for i in (3.85,7.35):
                u=x+4.4
                beam("Körfältslinje",mark,(x,i*side,deck(x)+.024),(u,i*side,deck(u)+.024),.16,.031)
        if j%2==1:
            for side in signs:
                y=side*11.18
                beam("Lyktstolpe",wire,(x,y,deck(x)),(x,y,deck(x)+8.8),.142,.142)
                beam("Armaturarm",wire,(x,y,deck(x)+8.75),(x,y-side*2.15,deck(x)+9.3),.115,.115)
                panel("Armatur",silver,x,y-side*2.36,deck(x)+9.28,.45,1.21,.21)
    # Inspektionsgång i fackverket, med kontinuerligt räcke och markerad mittpunkt.
    for side in signs:
        for i in range(29):
            x=-span+2*span*i/29
            xx=-span+2*span*(i+1)/29
            for off,z,w,d in ((13.87,-4.76,.66,.146),(14.16,-3.69,.062,.062)):
                beam("Servicestål",green,(x,side*off,deck(x)+z),(xx,side*off,deck(xx)+z),w,d)
            for k in range(4):
                u=x+(xx-x)*k/4
                panel("Räckesstolpe",green,u,side*14.15,deck(u)-4.21,.074,.071,1.13)
    # Längsgående huvudbalkar under däcket, expansionsfogar och inspektionsbryggor.
    for side in signs:
        for i in range(29):
            x=-span+2*span*i/29
            X=x+2*span/29
            beam("Livplåt",forest,(x,side*6.81,deck(x)-1.44),(X,side*6.81,deck(X)-1.44),.29,1.31)
            beam("Fläns",mint,(x,side*6.81,deck(x)-2.08),(X,side*6.81,deck(X)-2.08),.61,.14)
        x=span*side
        panel("Expansionsfog",wire,x,0,deck(x)+.011,.54,27.68,.016)
        for j in signs:
            panel("Fogskena",base,x+j*.21,0,deck(x)+.039,.061,27.68,.059)
            y=j*15.25
            panel("Inspektionsplattform",forest,x,y,100.16,8.56,6.41,.4)
            for t in signs:
                panel("Räcke",mint,x+t*4.22,y,101.38,.096,6.41,.114)
                panel("Räcke",mint,x,y+t*3.14,101.38,8.42,.096,.114)
                for k in range(-2,3):
                    panel("Räckesstolpe",mint,x+2.08*k,y+t*3.14,100.8,.084,.085,1.2)
            for k in range(8):
                panel("Sadelprofil",base,x-2.37+.675*k,y,107.32,.19,2.41,.63)
            panel("Navigationsljus",rose,x,y,108.49,.72,.72,.11)
            panel("Fenderlist",wire,x,y+j*4.51,1.62,13,.29,1.72)
            for k in range(-3,4):
                panel("Fendertimmer",base,x+1.93*k,y+j*4.72,1.61,.43,.42,2.64)
        # Före och efter mittersta farleden.
        for y in signs:
            panel("Farledsskylt",mark,50*side,13.98*y,deck(50)-3.2,2.51,.19,2.31)
            panel("Farledsfält",rose if y*side<0 else "#268454",50*side,14.1*y,deck(50)-3.2,1.91,.102,1.74)
    flush()

goteborg_skyline()

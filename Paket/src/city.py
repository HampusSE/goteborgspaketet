"""Byggnader kring evenemangsstråket, stationen och hamnen. Meter, Z upp."""
def goteborg_culture():
    from random import Random
    import bmesh
    rng=Random(1994)
    ink='#263942'
    silver='#B4BDB9'
    pearl='#E7E1D2'
    glass=['#456778','#567C8A','#70929B','#496678','#506D7C','#506E7E']
    rock='#AEABA5'
    smoke='#57666D'
    def B(x,y,z,w,d,h,col,b=0,a=0):
        kind="Byggnadsdel"
        if col in ("#BDAF99","#CBBBA3","#CCBFA9","#B6A88F","#C4B499","#D4C5AD","#AC9B83"):kind="Tegel"
        if col in ("#293B48","#3B4B58","#334456","#465969","#4F6475","#3D515D","#58818F","#678B99","#557684","#6D9096","#5E828D"):kind="Glas"
        if col in ("#73804A","#777F54","#858654","#858750","#837F51"):kind="Vegetation"
        box(kind,(x,y,z),(w,d,h),col,b,(0,0,a))
    def Q(v,col):
        kind="Glas" if col in ("#293B48","#3B4B58","#334456","#465969","#4F6475","#3D515D","#58818F","#678B99","#557684","#6D9096","#5E828D") else "Yta"
        mesh(kind,v,[(0,1,2,3)],col)
    def girder(a,b,w,d,col):
        u,v=Vector(a),Vector(b)
        r=(v-u).to_track_quat("Z","Y")
        box("Balk",(u+v)/2,(w,d,(v-u).length),col,rot=r)
    def wall(x,y,z,w,h,n,m,phi=0,c=None,frame=ink,g=.075):
        def p(u,v):return (x+u*cos(phi),y+u*sin(phi),z+v)
        for i in range(n):
            l=w*(i/n-.5)+g/2
            r=l+w/n-g
            for j in range(m):
                lo=h*j/m+g/2
                hi=lo+h/m-g
                Q([p(l,lo),p(r,lo),p(r,hi),p(l,hi)],rng.choice(c or glass))
        for i in range(n+1):
            X,Y,Z=p(w*(i/n-.5),h/2)
            B(X,Y,Z,g*1.1,g*1.35,h,frame,a=phi)
        for j in range(m+1):
            B(x,y,max(g/2,z+h*j/m),w+g,g,g,frame,a=phi)
    def facade(x,y,z,w,d,h,n,m,c=None,frame=ink):
        B(x,y,z+h/2,w,d,h,ink)
        for i,(u,v,L) in enumerate(((0,-d/2-.035,w),(w/2+.035,0,d),(0,d/2+.035,w),(-w/2-.035,0,d))):
            wall(x+u,y+v,z,L,h,n if not i%2 else max(2,round(n*d/w)),m,i*pi/2,c,frame)
    def wedge(x0,x1,y0,y1,z0,z1,t0,t1,col):
        v=[(x,y,z) for a,b in ((z0,z1),(t0,t1)) for x,y,z in ((x0,y0,a),(x1,y0,b),(x1,y1,b),(x0,y1,a))]
        mesh("Takfall",v,[(3,2,1,0),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)],col)
    def entrance(x,y,z,w,n):
        B(x,y,z+1.61,w,.41,3.22,ink)
        for j in range(n):
            X=x+w*((j+.5)/n-.5)
            B(X,y-.23,z+1.48,w/n-.12,.09,2.85,glass[2])
            B(X+.38*w/n,y-.32,z+1.36,.055,.1,.76,silver)
        B(x,y-.8,z+3.26,w+1,2.3,.15,silver,.03)
    def roofplants(x,y,n):
        for j in range(n):
            X=x+j*4.5
            B(X,y[0],y[1]+.65,3,5,1.3,smoke,.12)
            for i in range(3):
                B(X,y[0]-2.51,y[1]+.28+i*.34,2.7,.1,.15,ink)
            for s in (-1,1):
                cyl("Fläkt",(X,y[0]+s*1.16,y[1]+1.34),.91,.12,silver,n=12)
                cyl("Utblås",(X,y[0]+s*1.16,y[1]+1.413),.76,.04,ink,n=12)

    start("GöteborgsOperan")
    tile,clay,orange,blue='#B35846','#974A3C','#CC4223','#324F86'
    shell,white,iron='#E3CB9C','#EDEBE2','#454F4E'
    # Entrétorget ligger vid -Y. Kajen fortsätter utefter +X.
    # Scenverkstäderna i tegel byggs upp bakom salong, scenhus och publikdel.
    B(-5,33,6.54,50,85,13.08,tile,.21)
    B(-5,33,13.26,50.4,85.33,.39,smoke)
    B(-5,46,15.85,49.5,58,4.91,iron)
    for x in (20,-30):
        for j in range(15):
            y=13.7+4.22*j
            if x<0 and y<19:continue
            for z in (2.79,6.65,10.48):
                B(x+.003*x,y,z,.22,1.77,1.96,iron)
                B(x+.009*x,y,z,.089,1.54,1.74,glass[0])
                B(x+.011*x,y,z+.23,.065,1.62,.092,silver)
                B(x+.009*x,y,z-.99,.37,1.86,.13,clay)
        wall(x*.991,46,13.57,57.4,4.44,25,2,pi/2 if x>0 else -pi/2,frame=silver)
    wall(-5,75.59,8.2,49.4,4.61,23,2,pi)
    for i in range(4):
        B(-23.5+i*12.34,75.91,3.05,9,.76,6.1,smoke)
        for j in range(6):
            B(-23.5+i*12.34,76.32,.56+.887*j,8.84,.086,.091,iron)
    # Längsgående pulpettak med uppglasad nock och solceller
    wedge(-30.45,7,16.9,75.49,18.22,18.22,18.57,23.14,silver)
    wedge(7,20.56,16.9,75.49,18.21,18.21,20.51,18.56,'#A7B2B4')
    wall(7.08,46.19,20.59,58.4,2.4,29,1,pi/2,frame=pearl)
    for j in range(19):
        y=17.33+j*3.2
        girder((-30.45,y,18.63),(7,y,23.19),.1,.12,pearl)
        girder((7,y,20.56),(20.56,y,18.63),.1,.12,pearl)
    for i in range(6):
        x=-9.2+i*2.7
        for j in range(17):
            box('Solcellsglas',(x,20.31+j*3.2,18.72+(x+30.45)*.122),(2.65,3.09,.16),'#354A5E',rot=(0,-.1215,0))
    roofplants(-28,(7,16.77),2)
    # Lätt krökt vägg mot staden.
    B(-13,-16,8.21,45,68,16.42,shell)
    for k in range(16):
        def ux(j):return -35.55-5.3*sin(pi*j/16)
        def uy(j):return 18-68*j/16
        x,y,X,Y=ux(k),uy(k),ux(k+1),uy(k+1)
        Q([(x,y,0),(X,Y,0),(X,Y,16.37),(x,y,16.37)],shell)
        Q([(x,y,16.37),(X,Y,16.37),(-35.42,Y,16.37),(-35.42,y,16.37)],clay)
        for z in (4.11,8.33,12.51,16.39):
            girder((x,y,z),(X,Y,z),.199,.186,'#AC8E69')
    B(-13,-16,16.56,45.4,68.36,.32,smoke)
    for k in range(16):
        x,y,X,Y=ux(k),uy(k),ux(k+1),uy(k+1)
        if k in (3,4,5,11,12):continue
        for h in (8.59,12.79):
            wall((x+X)/2-.13,(y+Y)/2,h,3.74,1.72,3,1,atan2(Y-y,X-x),frame=iron)
    B(-39.8,-1.27,5.63,3.21,11.86,11.26,clay)
    wall(-41.47,-1.27,1.1,10.5,8.95,6,4,-pi/2,frame=silver)
    B(-41.54,-1.27,4.06,5.13,12.63,.37,silver)
    for y in (-6.5,3.9):B(-43.36,y,2.04,.36,.36,4.08,iron)
    # Scenhusets uppsvängda plåttak och dragstag.
    B(-9,-7.21,23.42,28,26.29,13.77,white)
    for y in (-20.46,6.06):
        for i in range(18):
            x=-23+i*28/18
            xx=x+28/18
            def rim(q):return 30.57+3.14*((q+9)/14)**2
            if y<0:
                wedge(x,xx,-20.4,6,30.23,30.23,rim(x),rim(xx),white)
                wedge(x,xx,-20.81,6.4,rim(x),rim(xx),rim(x)+.32,rim(xx)+.32,smoke)
                B(x,-7.19,rim(x)+.36,.1,27.23,.12,silver)
            for k in range(5):
                girder((x,y,rim(x)-k*2.85),(xx,y,rim(xx)-k*2.85),.16,.135,smoke)
            B(x,y,23.79,.084,.093,13.04,silver)
    B(-8.99,11.58,20.44,26.23,11,6.81,iron)
    wall(-8.99,17.15,21.13,25.89,2.39,17,1,pi,frame=silver)
    for x in (-23.09,5.09):
        for k in range(8):
            B(x,-7.24,17.46+1.63*k,.22,26.4,.15,silver)
        B(x,-7.24,31.49,.24,26.33,3.9,white)
        B(x,-7.24,33.78,.52,26.59,.49,smoke)
        for j in range(8):
            B(x+.18*(1 if x>0 else -1),-19.71+j*3.55,25.75,.174,.198,15.97,'#ACB5B1')
        for y in (-20.51,6.11):
            B(x,y,24.83,1.13,1.18,17.92,iron)
            for s in (-1,1):
                B(x+s*.56,y-.53,24.83,.21,.56,17.95,white)
                cyl("Toppmast",(x+s*.37,y,34.34),.068,3.74,smoke,n=6)
                girder((x-.83,y,33.51),(x+.79,y+s*.63,35.63),.102,.1,silver)
            for h in (33.95,34.94):
                B(x,y,h,2.47,.098,.104,silver)
                B(x,y,h,.109,2.44,.115,silver)
            for j in range(9):
                girder((x-.49,y-.62,17.1+1.79*j),(x+.49,y-.62,18.89+1.79*j),.078,.11,silver)
    # Salongens tegelfärgade mantel och den utkragande glasfoajén mot hamnen.
    X,Y=17,-16
    def at(a,r,z):return X+r*cos(a),Y+r*sin(a),z
    def drum(r0,r1,z,t,c):
        n=48
        v=[at(i*tau/n,r,h) for r,h in ((r0,z),(r1,t)) for i in range(n)]
        f=[tuple(reversed(range(n))),tuple(range(n,n*2))]+[(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)]
        mesh("Salong",v,f,c)
    for i in range(5):
        drum(31.3-.46*i,31.3-.46*i,.184*i,.184*i+.182,rock)
    drum(28.52,28.52,.9,9.93,ink)
    drum(30.21,30.21,9.91,10.32,smoke)
    drum(20.47,20.47,10.31,18.77,tile)
    drum(18.27,19.36,18.72,22.35,orange)
    drum(19.54,19.54,22.35,22.53,clay)
    for i in range(24):
        a,b=(i-12)*tau/48,(i-11)*tau/48
        t=(a+b)/2
        if i%2==0:
            x,y,_=at(b,20.52,11.42)
            wall(x,y,11.42,4.41,6.07,3,3,b+pi/2,frame='#263B3D',g=.142)
        if 6<=i<=17 and i%2==0:
            for d in (-1,1):
                girder(at(a,29.74,.81),at(a+d*.084,30.33,9.97),.33,.29,'#4A726A')
        for r,z,h,n in ((28.54,1.02,8.81,3),):
            x,y,_=at(t,r,z)
            wall(x,y,z,2*r*tan(pi/48)-(.093 if n==3 else .88),h,n,3,t+pi/2)
        if i%2==0:B(*at(a,20.53,14.55),.45,.49,8.45,clay,a=a)
        B(*at(a,29.03,5.36),.17,.18,8.94,iron,a=a)
        girder(at(a,29,6.84),at(a,30.43,10.17),.109,.149,silver)
        girder(at(a,18.28,18.82),at(a,19.43,22.36),.094,.12,silver)
        for z in (4.07,6.93,9.94):
            girder(at(a,28.83,z),at(b,28.83,z),.187,.26,silver)
        for j in range(0,4,3 if low else 1):
            girder(at(a,30.25+.087*j,9.82+.153*j),at(b,30.25+.087*j,9.82+.153*j),.09,.098,iron)
        # Svag lutning på kajtaket med radiella plåtfalsar
        def kt(q,r):
            return at(q,r,10.48+(30.41-r)*.089+.59*(1-cos(q)))
        Q([kt(a,20.34),kt(a,30.41),kt(b,30.41),kt(b,20.34)],'#849598')
        girder(kt(a,20.34),kt(a,30.41),.078,.13,silver)
        girder(kt(a,30.41),kt(b,30.41),.188,.24,iron)
        Q([at(a,30.25,10.27),at(b,30.25,10.27),kt(b,30.41),kt(a,30.41)],smoke)
        if 5<=i<=19:
            for z in (1.39,1.86):
                girder(at(a,29.24,z),at(b,29.24,z),.082,.086,silver)
            B(*at(a,29.24,1.32),.077,.089,1.31,iron)
    # Röd ram och trappa mot verkstadsdelen
    girder((23,13.96,12.24),(35,8.66,12.24),1.15,1.21,tile)
    for x,y in ((23,13.96),(35,8.66)):
        B(x,y,6.04,1.25,1.12,12.08,tile)
    for j in range(5):
        B(28.96,11.31+.46*j,.1*(5-j),12.28,.61,.2*(5-j),rock,a=-.416)
    # Infälld entré bakom blå keramik och fristående portal.
    B(-1,-41.24,6.94,40.86,21.28,13.88,ink)
    wall(10.49,-51.97,0,17.67,13.65,7,5,frame='#456059')
    wall(19.48,-41.3,0,20.97,13.76,10,5,pi/2,frame='#456059')
    B(-17.28,-46.4,7.56,36.78,19.6,15.12,blue)
    B(-17.26,-46.41,15.33,37.87,20.37,.41,smoke)
    for i in range(9):
        x=-33+i*4
        B(x,-56.27,7.54,.18,.22,14.94,'#263E65')
        for k in range(3):
            xx=x+1.96
            z=4.2+k*3.49
            B(xx,-56.284,z,.12,.17,3.47,'#44679D')
            B(xx,-56.29,z+1.7,3.91,.197,.12,'#243C62')
            if not low and k:
                for l in range(4):
                    girder((x+.41+.66*l,-56.32,z-1.42),(x+1.31+.64*l,-56.36,z+.97),.065,.085,'#4567A0')
    B(-17.27,-56.31,1.18,36.74,.35,2.36,'#999793')
    for x in (-12.5,-4.5):
        entrance(x,-56.51,0,3.01,2)
        for side in (-1,1):
            B(x+side*1.78,-56.69,2.24,.39,.69,4.48,rock)
        B(x,-56.67,4.47,3.96,.68,.39,pearl)
    # Rundat hörn i glasbetong, med plåtsarg.
    for z,r,h,c in ((1.38,2.65,2.76,silver),(8.64,2.59,11.76,'#52706E'),(14.86,2.93,.77,blue),(15.34,3.33,.33,silver)):
        cyl("Glasbetong",(-17.56,-56,z),r,h,c,n=24)
    for j in range(0,19,3 if low else 1):
        cyl("Fog",(-17.56,-56,3.22+j*.59),2.61,.045,iron,n=24)
    B(-17.56,-58.72,10.21,4.38,.22,5.72,'#142A38')
    for j in range(11):
        B(-17.56,-58.862,8.19+.41*j,3.51-.25*j,.066,.148,'#8B839C',a=0)
    B(-27.66,-56.51,9.32,14.38,.56,7.57,ink)
    for i in range(17):
        B(-34+i*.79,-56.83,9.32,.731,.08,6.82,'#554785' if i%2 else '#292856')
    entrance(10.15,-52.24,0,11.23,7)
    for i in range(8):
        x=3.56+i*1.95
        girder((x,-52.13,5.34),(x,-57.16,3.62),.095,.095,iron)
        B(x,-54.39,3.68,.112,5.88,.141,silver)
    B(10.15,-54.79,3.57,14.56,5.33,.149,'#689093')
    # Glasbågen på övre planet och skärmtakets korsande dragstänger
    def fan(j,z):
        a=(j-6)*.127
        return 10.27+12.71*sin(a),-42.92-12.71*cos(a),z
    for j in range(12):
        u,v,_=fan(j+.5,6)
        wall(u,v,5.15,1.61,8.36,1,4,(j-5.5)*.127,frame='#436759')
        Q([fan(j,13.67),fan(j+1,13.67),(fan(j+1,5)[0],-51.71,13.67),(fan(j,5)[0],-51.71,13.67)],pearl)
        Q([fan(j,5.1),fan(j+1,5.1),(fan(j+1,5)[0],-51.71,5.1),(fan(j,5)[0],-51.71,5.1)],smoke)
        for h in (5.09,9.11,13.54):
            girder(fan(j,h),fan(j+1,h),.28,.19,silver)
        x=3.12+j*1.17
        for d in (-1,1):
            girder((x,-52.27,3.69),(x+1.17*d,-57.42,3.73),.077,.091,iron)
        B(x,-56.92,3.47,.31,.31,.12,'#FFECB6')
    # Avsmalnande förbindelse mot kajens glasfasad
    for j in range(10):
        p=lambda k,z:(19.31+k*2.11,-51.87+k*1.962,z)
        x,y,_=p(j+.5,0)
        wall(x,y,.04,2.89,9.71,2,4,atan2(1.962,2.11),frame='#49605F')
        girder(p(j,9.9),p(j+1,9.9),.43,.39,silver)
        mesh("Solfjäder",[p(j,10.13),p(j+1,10.13),(19.31,-25,14.58)],[(0,1,2)],silver)
        girder(p(j,10.15),(19.31,-25,14.58),.14,.13,smoke)
    # Slut undersidan av glasgången och rita förbindande takfot.
    mesh("Sockel",[(19.31,-51.87,.095),(40.41,-32.25,.095),(19.31,-25,.095)],[(0,2,1)],smoke)
    girder((19.31,-51.87,.15),(40.41,-32.25,.15),.41,.29,smoke)
    girder((19.31,-51.87,10.03),(40.41,-32.25,10.03),.36,.41,iron)
    # Mellan entré och salong täcks förbindelsen av ett lägre glastak.
    B(3,-30,10.64,34,11.44,12.15,white)
    for k in range(10):
        B(-12+k*3.23,-30.32,16.79,3.04,9.43,.181,glass[2])
    wall(20.05,-34.16,4.59,13.13,11.53,5,4,pi/2)
    # Den vita stäven har fyra fält som solfjädrar mot det spetsiga takhörnet.
    # Överkanten faller mot salongen. En egen takskiva kan kraga ut
    # ytterligare över glaset utan att skära genom fasadens skyltfält.
    def prow(x0,x1,y0,y1,z0,z1,t0,t1,fall,d,col):
        v=[]
        for top in (0,1):
            for x,y,base,h in ((x0,y0,z0,t0),(x1,y0,z1,t1),(x1,y1,z1,t1),(x0,y1,z0,t0)):
                z=h-fall*(y-y0)
                v.append((x,y,z if top else (base if d==0 else z-d)))
        mesh("Stäv",v,[(3,2,1,0),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)],col)
    prow(-22,19.28,-52.61,-33,12.71,13.74,16.86,25.37,.166,0,white)
    prow(-23,23.46,-56.18,-32.55,0,0,17.74,27.34,.166,.394,'#596465')
    for j in range(19):
        x=-22.74+j*2.52
        t=17.81+(x+23)*.20663
        girder((x,-56.16,t),(x,-32.54,t-3.92),.07,.116,silver)
    for y,z,w,h in ((-47,21.9,3.54,1.69),(-42.82,18.43,2.1,2.57),(-48,18.04,2.41,1.31),(-38.79,18.1,1.81,1.54)):
        wall(19.36,y,z-h/2,w,h,2,1,pi/2,frame=silver)
    for z in (14.66,15.92,19.94):
        B(19.35,-42.87,z,.174,19.63,.127,smoke)
    for y in (-51.43,-44.3,-39.52):
        B(19.33,y,18.67,.113,.087,9.82,silver)
    for x in (-7.92,-3.02,1.88,6.78,11.68):
        cyl("Avluftning",(x,-43.1,16.3+(x+23)*.20663),.39,2.17,smoke,n=10)
        cyl("Huv",(x,-43.1,17.35+(x+23)*.20663),.46,.17,iron,n=10)
    for i in range(4):
        girder((-21,-52.72,13.76+i*.5),(21,-52.72,13.82+i*2.57),.138,.108,smoke)
    for j in range(4):
        girder((-22.97,-52.53-j*1.14,16.6+j*.188),(23.46,-52.53-j*1.14,26.22+j*.188),.129,.119,smoke)
    for i in range(18):
        x=-22+i*2.54
        B(x,-52.69,16.96+(x+22)*.20663,.117,3.49,.152,silver)
        B(x,-53.86,16.85+(x+22)*.20663,.31,.38,.125,'#FFDB97')
    girder((19.97,-52.86,12.02),(22.11,-52.86,27.23),.065,.072,iron)
    label("GÖTEBORGSOPERAN",(9.55,-52.69,21.04),1.52,ink,(pi/2,-.198,0))
    # Fristående ram längs torgets hamnsida, inte parallell med stäven.
    girder((15.2,-79.82,13.15),(21.64,-48,13.15),1.03,1.53,'#CB825C')
    for i in range(6):
        y=-79.34+i*6.16
        px=15.3+1.24*i
        B(px,y,6.255,1.04,.92,12.51,'#CB825C')
        B(px,y,.58,1.12,1.04,1.16,pearl)
        if i<5:
            B(px+.62,y+3.08,12.27,.39,.53,.27,'#FFE9B3')
            if i>=2: wall(px+.62,y+3.08,.24,5.22,11.97,2,4,1.372,c=['#314848'])

    start("Världskulturmuseet")
    # Betonglänga mot Södra vägen, sammanhängande glaskropp mot berget.
    light='#CFCFCA'
    cold='#BABBB7'
    lead='#455157'
    blueglass=['#58818F','#678B99','#557684','#6D9096','#5E828D']
    def cement(x,y,z,w,d,h,col=light):
        box("Betong",(x,y,z),(w,d,h),col,.034)
    facade(-1,-6,0,56,22,4.27,29,2,c=blueglass,frame=lead)
    cement(0,-3.6,13.4,60,25.8,18.3)
    cement(0,-6.38,7.19,60.09,31.24,5.88,'#C8C9C5')
    cement(2,-6.4,13.46,64.14,31.22,6.67,light)
    cement(26,-1.29,2.14,8,21.7,4.28)
    cement(-26,1.56,2.14,8,15.78,4.28)
    # Övre kontorslängans fönsterband rundar gaveln mot Korsvägen
    for z in (16.92,19.53):
        wall(-.12,-16.56,z,57.7,1.93,33,1,c=blueglass,frame=silver,g=.109)
        span=23.54 if z<19 else 20.86
        wall(-30.06,-16.43+span/2,z,span,1.91,13,1,-pi/2,c=blueglass,frame=silver,g=.105)
        span=19.26 if z<19 else 22.09
        wall(30.06,-16.43+span/2,z,span,1.91,13,1,pi/2,c=blueglass,frame=silver,g=.105)
    for x in (-30.02,30.02):
        for z in (4.38,10.07,16.76,19.2):
            B(x,-3.22,z,.047,25.39,.068,'#929693')
    # Skylt ovan fönsterband, vepa på långsmal ljuslåda på entrégaveln
    B(-30.081,-10.65,22.03,.15,11.67,1.02,'#242E36')
    label("VÄRLDSKULTURMUSEET",(-30.177,-10.65,22.03),.852,'#FFFAEF',(pi/2,0,-pi/2))
    def art(sx,cy,cz,L,H):
        side=1 if sx>0 else -1
        B(sx,cy,cz,.17,L,H,ink)
        for j in range(25):
            t=(j+.5)/25
            x=sx+side*.11
            y=cy+(t-.5)*L
            v=sin(t*12-.82)
            red=('#682E33','#7D3937','#9D4A3E','#AB5143','#BA573C')[round((1+v)*1.99)]
            B(x,y,cz,.084,L*.0395,H*.94,red)
            Z=cz+.19*H*cos(t*8)
            B(x+side*.063,y,Z,.069,L*.0398,H*(.121+.079*v),'#D98D58')
            if not low:
                B(x+side*.065,y,cz+.32*H*v,.054,.14,.189*H,'#5F3031')
    art(-30.14,-12.09,13.56,18.98,5.83)
    for z in (10.53,16.54):
        B(-30.27,-12.09,z,.69,19.1,.143,lead)
        B(-30.47,-12.09,z+(.094 if z<11 else -.094),.14,18.44,.076,'#FFE5B2')
    # Entrén ligger i skarven mellan den slutna längan och glasatriet.
    B(-30.46,13.75,1.89,1.12,8.48,3.78,lead)
    B(-31.12,13.74,3.12,.23,8.49,1.06,'#B8491D')
    B(-31.16,13.75,3.74,1.06,8.59,.23,lead)
    for j in range(6):
        y=10.4+j*1.336
        B(-31.062,y,1.31,.1,1.237,2.42,'#355769')
        B(-31.142,y+(-.46 if j%2 else .46),1.26,.092,.057,.92,silver)
        if j%2:B(-31.32,y-.67,3.33,.16,.29,.12,'#FFE2A6')
    # Mur vid entréterrassens låga del
    cement(-36.27,20.07,1.32,12.76,.51,2.64,cold)
    label("VÄRLDSKULTURMUSEET",(-36.27,19.779,1.26),.8,'#202A32')
    cement(-36.27,22.5,1.29,12.76,4.46,2.58,cold)
    for j in range(15):
        B(-42.48+j*.87,20.08,3.12,.055,.05,.97,lead)
    B(-36.33,20.08,3.61,12.65,.081,.072,lead)
    B(-36.33,23.91,3.21,12.65,.081,1.27,lead)
    cement(-2,-1.46,22.69,55,21.64,.36,cold)
    B(-2,-1.13,23.24,49,20.44,.95,'#545E60')
    for j in range(14):
        B(-25.3+j*3.59,-1.13,23.76,.11,20.38,.08,lead)
    # Större glasatrium, indraget i förhållande till gaveln.
    facade(0,17.09,0,59.86,15.46,22.43,19,10,c=blueglass,frame=lead)
    for x in (-30.09,30.09):
        for j in range(5):
            B(x,10.36+3.46*j,11.28,.197,.133,22.4,lead)
        for j in range(8):
            B(x,17.09,2.52+j*2.59,.171,15.62,.147,lead)
        girder((x,10.22,17.83),(x,24.26,22.44),.144,.173,silver)
    for j in range(24):
        B(-28.82+j*2.51,17.05,22.53,2.42,15.65,.203,rng.choice(blueglass))
        B(-29.99+j*2.51,17.05,22.69,.105,15.71,.161,lead)
    for k in range(5): B(-.01,10.22+3.52*k,22.76,59.94,.127,.123,lead)
    # Låg volym mot berget, indraget glasparti och serveringsterrass
    cement(-4,28.17,2.18,49.5,7.11,4.36,cold)
    B(-4,27.56,6.12,49.55,5.96,3.57,lead)
    wall(-4,30.61,4.4,49.29,3.38,24,2,pi,c=blueglass,frame=lead)
    for x in (-28.83,20.83):
        wall(x,27.68,4.41,5.63,3.38,3,2,pi/2 if x>0 else -pi/2,c=blueglass)
    B(-4,28.11,8.03,50.09,7.29,.79,smoke)
    B(-4,28.19,8.49,49.96,7.09,.16,'#A28A70')
    for j in range(18):
        B(-4,25.08+j*.38,8.591,49.93,.031,.067,'#695E52')
    for j in range(40):
        B(-28.94+j*1.28,31.69,9.12,.061,.061,1.16,lead)
    for z in (8.85,9.24,9.68):
        B(-4,31.69,z,50,.067,.067,silver)
        for x in (-28.96,20.96):
            B(x,28.26,z,.066,6.97,.071,silver)
    for x in (-28.96,20.96):
        for j in range(5): B(x,25.16+j*1.34,9.12,.06,.062,1.16,lead)
    for j in range(4):
        x=2.06+j*4.86
        cyl("Cafébord",(x,28.46,9.34),.68,.083,'#D6C9B6',n=12)
        cyl("Fot",(x,28.46,8.95),.11,.76,smoke,n=8)
        if not low:
            for d in (-1,1):
                B(x+d*.91,28.46,9.01,.46,.49,.076,lead)
                B(x+d*1.126,28.46,9.24,.059,.49,.47,smoke)
                for u in (-.18,.18):
                    B(x+d*.91,28.46+u,8.78,.057,.057,.42,lead)
    for j in range(5):
        x=-25.85+j*2.83
        B(x,27.64,9.17,2.72,5.28,1.21,lead)
        B(x,27.67,9.84,2.61,5.19,.17,silver)
        for p in range(5): B(x,30.35,8.74+.188*p,2.41,.11,.08,ink)
    for y in (-10.37,6.68):
        B(30.097,y,1.63,.19,2.23,3.24,'#92989A')
        B(30.21,y,1.63,.06,2.05,3.15,cold)
        B(30.27,y-.73,1.32,.09,.047,.55,lead)
    # Nedsänkt, inramad bildyta i gaveln. Motivet är en egen neutral
    # färgkomposition, oberoende av utställning och säsong.
    art(34.109,-7.44,13.47,26.06,4.51)
    for h in (10.91,16.05):
        cement(34.43,-7.44,h,1.06,27.78,.91)
    for yedge in (-20.77,5.89):
        cement(34.43,yedge,13.47,1.06,1.11,5.04)
    # Utkragande fönsterlåda med blank metall under glaset
    B(-21.55,-23.32,4.97,9.51,2.76,1.43,silver)
    facade(-21.55,-23.32,5.68,9.51,2.76,4.55,5,1,c=blueglass,frame=ink)
    B(-21.55,-23.32,10.28,9.66,2.94,.13,lead)
    for j in range(6):
        B(-26.26+j*1.884,-24.74,4.97,.048,.077,1.39,lead)
    for j in range(22):
        x=-29.67+j*2.832
        for z,h in ((7.14,5.65),(13.51,6.44)):
            if x<-16 and z<10:continue
            B(x,-22.04,z,.023,.042,h,'#ACABA5')
            if not low:
                for u in (-.43,.43):
                    for zz in (z-h/2+.63,z+h/2-.63):
                        cyl("Formstag",(x+u,-22.071,zz),.049,.057,'#7B8081',(pi/2,0,0),n=6)
    for x in range(-27,29,5):
        B(x,-19.54,4.19,.069,4.94,.115,smoke)
        B(x+1.87,-19.68,4.16,.39,.39,.176,'#FFE5B2')
    for i in range(6):
        B(2,-21.88,16.94+i*.149,63.45,.072,.054,silver)
        B(33.91,-8.13,16.97+i*.149,.073,27.57,.049,silver)
    for i in range(23):B(-29.61+i*2.867,-21.88,17.28,.069,.094,.991,lead)
    for k in range(10):B(33.91,-21.13+k*2.965,17.24,.073,.093,.968,lead)

    for x in range(-28,29,4):
        cyl("Pollare",(x,-20.71,.48),.094,.96,ink,n=8)
        cyl("Reflex",(x,-20.71,.85),.098,.086,pearl,n=8)

    start("Göteborg Grand Central")
    # Östgavel åt +X, boulevard mot -Y. Sex successivt bredare takfält,
    # iakttagna ovanifrån och från norra långsidan.
    bricks=['#BDAF99','#CBBBA3','#CCBFA9','#B6A88F','#C4B499','#D4C5AD']
    edge='#AC9B83'
    frame='#373836'
    bronzeglass=['#293B48','#3B4B58','#334456','#465969','#4F6475','#3D515D']
    bounds=[-58,-41,-24,-7,11,34,58]
    depths=[26,31,36,41,46,51]
    def front(x,y,phi,L,openings,bays,major=False,offset=0):
        c,s=cos(phi),sin(phi)
        def p(u,v,h):return x+u*c+v*s,y+u*s-v*c,h
        def piece(u,v,h,w,d,H,col):B(*p(u,v,h),w,d,H,col,a=phi)
        width=L/bays
        # Construct façade in four levels around the arch openings.
        def height(u):
            return max([0]+[z+(h-z)*sqrt(max(0,1-((u-mid)/r)**2)) for mid,r,h,z,sign in openings if abs(u-mid)<r])
        for j in range(bays):
            u=(j+.5)*width-L*.5
            z0=height(u)
            for k,(lo,hi) in enumerate(((0,4.4),(4.4,9.3),(9.3,14.18),(14.18,19.65))):
                lo=max(z0,lo)
                if hi-lo<.15:continue
                head=.25 if k==0 else .8 if k==1 else 1.54 if k==3 else .98
                if k<2 and z0>0 or hi-lo<head+.22:
                    piece(u,.13,(lo+hi)/2,width+.002,.19,hi-lo,rng.choice(bricks))
                    continue
                piece(u,.12,(lo+hi)/2,width,.21,hi-lo,rng.choice(bricks))
                piece(u,.246,(lo+hi-head)/2,width*(.64 if k else .85),.11,hi-lo-head,frame)
                faceColor=rng.choice(bronzeglass)
                piece(u,.307,(lo+hi-head)/2,width*(.56 if k else .76),.022,hi-lo-head-.15,faceColor)
                if k==3:
                    piece(u,.255,18.75,width-.27,.076,.102,edge)
        for j in range(bays+1):
            u=width*j-L*.5
            z0=height(u)
            piece(u,.427,(19.77+z0)/2,.33 if major else .4,.84,19.77-z0,rng.choice(bricks))
        for h in (9.42,14.24,19.74):
            piece(0,.438,h,L+.39,.91,.217 if h<19 else .39,bricks[1])
        for mid,r,h,z,sign in openings:
            # Tre förskjutna tegelbågar, raka smygar under anfanget.
            def contour(a,dr=0,layer=0):
                return p(mid+(r-dr)*cos(a),layer,z+(h-z-dr)*sin(a))
            n=24 if not low else 14
            ri=r-1.11
            extr=(.004,.244,.534,.846)
            for k in range(n):
                a=tau*k/(2*n)
                b=tau*(k+1)/(2*n)
                u,v=mid+r*cos(a),mid+r*cos(b)
                Q([contour(a,0,.393),p(u,.393,9.364),p(v,.393,9.364),contour(b,0,.393)],rng.choice(bricks))
                for j in range(3):
                    dr=.37*j
                    d=extr[3-j]
                    d2=extr[2-j]
                    frameCol=rng.choice(bricks)
                    Q([contour(a,dr,d),contour(b,dr,d),contour(b,dr+.37,d),contour(a,dr+.37,d)],frameCol)
                    Q([contour(a,dr+.37,d),contour(b,dr+.37,d),contour(b,dr+.37,d2),contour(a,dr+.37,d2)],edge)
                Q([contour(a,1.11,.018),contour(b,1.11,.018),p(mid+ri*cos(b),.018,0),p(mid+ri*cos(a),.018,0)],bronzeglass[2])
            for t in (-1,1):
                for i in range(3):
                    piece(mid+t*(r-.185-.37*i),.42-.135*i,z/2,.37,.84-.27*i,z,bricks[i])
            for i in range(-3,4):
                u=ri*i/4
                H=z+(h-z-1.11)*sqrt(1-(u/ri)**2)
                piece(mid+u,.095,H/2,.078,.115,H,frame)
            piece(mid,.107,3.3,ri*2,.115,.1,frame)
            if sign:
                doorW=min(ri*1.72,7.76)
                piece(mid,.17,1.6,doorW,.25,3.2,frame)
                for k in range(5):
                    piece(mid+doorW*(k-2)/5,.306,1.44,doorW/5-.085,.066,2.77,rng.choice(bronzeglass))
                piece(mid,.207,3.69,doorW+.4,.24,.92,'#34414B')
                label("CENTRALSTATION",p(mid,.366,3.71),min(.773,doorW/9.81),'#FFF7DC',(pi/2,0,phi))
                if major:
                    label("Göteborgs central",p(mid,.346,3.019),.31,'#FFF7DC',(pi/2,0,phi))
    # Doppa inte takfälten i varandra. Den raka sydväggen får ett eget fasadsystem.
    for i,(l,r,d) in enumerate(zip(bounds,bounds[1:],depths)):
        X=(l+r)/2
        B(X,25.5-d/2,9.87,r-l,d,19.74,bricks[1])
        B(X,25.5-d/2,19.844,r-l,d,.208,'#766B5B')
        if i<4:
            openings=[(0,6.52,9.22,3.03,i in (1,3))]
        else:
            openings=[(-5.65,5.51,9.22,3.71,True),(5.65,5.51,9.22,3.71,False)]
        front(X,25.5-d,0,r-l,openings,round((r-l)/1.61))
        if i:
            front(l,28-d,-pi/2,5,[],3)
        B(X,25.64-d,20.11,r-l,.31,.49,bricks[2])
        if i:
            B(l+.13,28-d,20.11,.31,5,.49,bricks[2])
    front(58,0,pi/2,51,[(0,12.74,9.34,.83,True)],32,True)
    front(-58,12.5,-pi/2,26,[(0,7.41,9.28,1.89,True)],16)
    front(0,25.5,pi,116,[(u,6.65,9.3,3.0,k in (0,4)) for k,u in enumerate((-43,-22,0,22,43))],72)
    # Takens sedumfält, ljusgård, solpaneler och teknikrum.
    for x,y,w,d in ((50,-15,8,11),(36,-15,16,6),(15,-9,16,7),(0,-5,9,7),(-13,-3,14,4),(-34,4,14,5),(-47,5,9,5),(21,16,14,4),(43,16,15,7),(3,4,9,9)):
        B(x,y,20.04,w+.37,d+.37,.22,edge)
        for j in range(5):
            for k in range(3):
                B(x+(j-2)*w/5,y+(k-1)*d/3,20.18,w/5+.003,d/3+.003,.084,rng.choice(['#73804A','#777F54','#858654','#858750','#837F51']))
    for x,w in ((-42,28),(-16,22),(7,21)):
        B(x,20.86,20.18,w+.32,7.3,.39,frame)
        for i in range(12):
            for j in range(3):
                B(x+(i-5.5)*w/12,18.51+j*2.35,20.43,w/12-.051,2.29,.135,rng.choice(['#35465D','#323F51','#323F56']))
    for x,y,w,d,h in ((-17,10,26,10,2.69),(51,11,6,16,2.14)):
        B(x,y,20.53,w,d,1.1,'#615950')
        for k in range(6):
            B(x,y,21.08+h*(k+.5)/6,w-.86*k,d-.81*k,h/6+.01,'#67584D' if k%2==0 else '#786A5D')
        for sign in (-1,1):
            B(x+sign*(w-5)*.24,y,21.16+h,(w-5)*.36,2.16,.19,smoke)
    B(31,2,20.67,22,15,1.43,frame)
    for k in range(12):
        for j in range(8):
            B(20.96+k*1.82,-4.38+1.82*j,21.48,1.765,1.762,.18,rng.choice(bronzeglass[1:4]))
    for i in range(17):
        B(54.5,-20.4+i*2.17,21.22,.11,.14,2.55,edge)
        B(50.6,-20.4+i*2.17,21.22,.11,.14,2.55,edge)
    for side in (-1,1): B(52.56+side*1.95,-3.22,22.45,.12,34.87,.17,edge)
    for i in range(29):
        B(52.62,-20.4+i*1.22,22.58,4.57,.108,.19,bricks[1])

goteborg_culture()

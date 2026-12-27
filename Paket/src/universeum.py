"""Universeum, Södra vägen. Local axes follow the entrance and run into the site.
See REALISM.md for the plan, section and as-built references. Distances in m.
"""
def science_centre():
    from random import Random
    rng=Random(5197)
    start("Universeum med Wisdome")
    slate='#344044';steel='#58666B';silver='#ACB4B1';timber='#BD926E';oak='#D3AD80';iron='#384047'
    glass=['#53717E','#4D6877','#475E6A','#385363','#405A64']
    silk=['#B6C5C6','#BFCAC8','#BAC6C6','#B6C1C3','#CBD2CE']
    shingle=['#AD9281','#B79B88','#AB9487','#BD9F89','#AF9482','#BAA294','#A58D81']
    def boxat(tag,x,y,z,w,d,h,c,ang=0):
        box(tag,(x,y,z),(w,d,h),c,0,(0,0,ang))
    def beam(a,b,w,h,c,tag='Träbalk'):
        a,b=Vector(a),Vector(b)
        if (b-a).length>.00001:box(tag,(a+b)*.5,(w,h,(b-a).length),c,0,(b-a).to_track_quat('Z','Y'))
    def plate(tag,p,c):
        mesh(tag,p,[tuple(range(len(p)))],c)
    def prism(tag,foot,z,h,c):
        n=len(foot)
        zs=[h]*n if isinstance(h,(float,int)) else h
        mesh(tag,[(x,y,z) for x,y in foot]+[(x,y,t) for (x,y),t in zip(foot,zs)],[tuple(reversed(range(n))),tuple(range(n,2*n))]+[(i,(i+1)%n,n+(i+1)%n,i+n) for i in range(n)],c)
    def ribbon(a,b,z0,z1,count,cols,w=.115,frame=steel,tag='Glas'):
        x,y=a;dx,dy=b[0]-x,b[1]-y;length=hypot(dx,dy);angle=atan2(dy,dx)
        def local(u,t,z):return (x+dx*u+dy*t/length,y+dy*u-dx*t/length,z)
        plate(tag,[local(0,0,z0),local(1,0,z0),local(1,0,z1),local(0,0,z1)],cols[0])
        for j in range(count):
            if not low:
                plate(tag,[local(u,.017,z) for u,z in [(j/count,z0),((j+1)/count,z0),((j+1)/count,z1),(j/count,z1)]],rng.choice(cols))
        for j in range(count+1):
            boxat('Spröjs',*local(j/count,.05,(z0+z1)/2),w,.11,z1-z0,frame,angle)
        for z in [z0,z1]:
            boxat('Stålram',*local(.5,.07,z),length,.16,w*1.6,frame,angle)
    # The roof and the building have oblique plans. The south gable recedes
    # towards the stairs; the transparent ground floor sits under channel glass.
    main=[(1.3,1.3),(55,1.3),(75,25),(41,57),(13,19)]
    prism('Betong',main,0,17.1,'#68665E')
    prism('Träpanel',[(9,6.3),(52,6.3),(72,25),(41,55),(16,19)],17.08,21.21,timber)
    prism('Kontor',[(40,54),(73,23),(100,52),(69,81)],0,20.33,'#777674')
    prism('Takplåt',[(40,54),(73,23),(100,52),(69,81)],20.31,20.62,iron)
    for i in range(3):
        a,b=main[i],main[(i+1)%len(main)]
        n=round(dist(a,b))
        ribbon(a,b,5.92,16.98,n,silk,.091,'#697276')
        for z in [6.0,16.98]:
            beam((*a,z),(*b,z),.31,.30,iron,'Takplåt')
    ribbon(main[4],main[0],5.97,16.94,19,silk)
    # Commercial glazing, exposed concrete supports and transparent corner.
    for j in range(5):
        x=1.3+10.74*j
        ribbon((x,1.264),(x+10.74,1.264),.26,5.68,5,glass,.098,slate)
        boxat('Betongpelare',x,1.096,2.935,.61,.72,5.87,'#C1BCAD')
        for z in [.29,3.54,5.72]:boxat('Stålprofil',x+5.37,1.125,z,10.7,.18,.142,slate)
        if j>1:
            for n in range(4):
                boxat('Trähylla',x+5.37,1.076,.64+n*.398,8.87,.035,.086,timber)
                if low:continue
                for m in range(10):
                    boxat('Böcker',x+1.23+m*.92,1.047,.841+n*.398,.708,.012,.248,rng.choice(['#D0A467','#9C7361','#B3C4B5','#8C6759','#769491']))
    boxat('Betongbalk',28,1.131,5.83,54.1,.558,.373,'#BEBCB3')
    # Main entrance, revolving doors with curved glazing.
    for x in [7.28,13.07]:
        cyl('Glas',(x,.65,1.77),2.06,3.40,'#334F5D',n=30)
        for z,t in [(.13,.25),(3.43,.34)]:cyl('Stål',(x,.65,z),2.14,t,iron,n=30)
        for j in range(11):
            a=pi*j/10
            cyl('Dörram',(x-2.067*cos(a),.65-2.067*sin(a),1.78),.059,3.16,slate,n=6)
    boxat('Skylt',10.26,.60,4.616,12.41,.2,1.87,'#233846')
    label('universeum',(10.26,.482,4.60),1.74,'#F9FCFA')
    # The window vinyls refer to science themes visible along Södra vägen.
    for j in range(3):
        x=28+j*10.74
        sphere('Glasdekal',(x,1.022,4.4),(.966,.023,.94),['#4BADAE','#BEB5BB','#BF5784'][j])
        for k in range(24):
            def ring(a):return (x+1.67*cos(a),.945,4.4+.41*sin(a)+.72*cos(a))
            beam(ring(k*tau/24),ring((k+1)*tau/24),.076,.071,'#ABCBE2','Glasdekal')
        sphere('Glasdekal',(x+1.58,.963,5.26),(.18,.038,.18),'#CFCECA')
    # Recessed terrace with wooden balustrade under the roof.
    for j in range(18):
        x=9.4+j*2.39
        boxat('Fönster',x+1.10,6.21,19.24,2.25,.25,3.74,glass[j%4])
        boxat('Träpelare',x,6.044,19.20,.19,.32,4.07,oak)
        boxat('Träräcke',x,4.31,18.43,.16,.18,2.34,timber)
        if not low:
            for n in range(1,7):boxat('Träräcke',x+n*.341,4.31,18.15,.082,.14,1.41,oak)
    for z in [17.36,18.82,19.37]:boxat('Träräcke',30.15,4.29,z,42.19,.28,.185,oak)
    # Sixteen folded roof bays, individually cut at the sloping rear edge.
    def roof(i,t,h):
        x=i/16
        return Vector((55.3*x*(1-t)+(41.4+34.5*x)*t,(56.9-32.5*x)*t,h))
    for j in range(16):
        for a,b,h1,h2 in [(j,j+.79,23.28,21.76),(j+.79,j+1,21.76,23.28)]:
            p=[roof(a,0,h1),roof(b,0,h2),roof(b,1,h2),roof(a,1,h1)]
            plate('Glas',p,rng.choice(['#688394','#89A4B1','#7A949F']) if a==j else '#A6BEC5')
            beam(p[0],p[1],.21,.29,oak)
            beam(p[0],p[3],.19,.29,silver,'Plåt')
            if not low:
                for k in range(1,11):
                    beam(roof(a,k/11,h1+.05),roof(b,k/11,h2+.05),.072,.106,iron,'Spröjs')
        for t in ([.004,.32,.65,.996] if not low else [.004,.996]):
            beam(roof(j,t,21.402),roof(j+1,t,21.402),.34,.33,timber)
            beam(roof(j,t,23.18),roof(j+.22,t,21.42),.2,.25,oak)
            beam(roof(j+.22,t,21.42),roof(j+.66,t,22.03),.2,.21,oak)
        beam(roof(j,.003,21.42),roof(j,.994,21.42),.26,.43,timber)
        for t in range(0,8 if not low else 0):
            beam(roof(j,t/8,21.45 if t%2 else 23.11),roof(j,(t+1)/8,23.11 if t%2 else 21.45),.164,.2,timber)
    beam(roof(16,0,21.48),roof(16,1,21.48),.43,.51,timber)
    # Opaque exhibition core. The rainforest follows the triangular hillside.
    # The technical roof is recessed behind a folded edge.
    for i in range(12):
        beam((42+i*2.33,54+i*2.13,20.68),(73+i*2.25,24+i*2.25,20.68),.086,.16,'#737777','Takplåt')
    for a,b1 in [((40,54),(73,23)),((73,23),(100,52)),((100,52),(69,81)),((69,81),(40,54))]:
        beam((*a,20.85),(*b1,20.85),.37,.68,steel,'Takplåt')
    for k in range(4):
        x,y=54+k*3.35,53+k*3.48
        boxat('Ventilation',x,y,21.38,4,5.55,1.54,'#9D9F96',.83)
        for t in [-1,1]:
            cyl('Fläkt',(x+.88*t,y-.83*t,22.26),1,.25,iron,n=16)
            cyl('Fläkt',(x+.88*t,y-.83*t,22.411),.32,.09,silver,n=10)
    p,q,r=(69,81),(100,52),(99.5,91.4)
    prism('Sten', [p,q,r],0,[18.1,18.1,18.1],'#67625B')
    prism('Glas',[p,q,r],18,[27.3,27.3,33.6],'#496678')
    for a,b,ha,hb in [(p,q,27.3,27.3),(q,r,27.3,33.6),(r,p,33.6,27.3)]:
        for i in range(14):
            t=i/14;x=a[0]+(b[0]-a[0])*t;y=a[1]+(b[1]-a[1])*t
            beam((x,y,18),(x,y,ha+(hb-ha)*t),.19,.19,silver,'Spröjs')
        for z in [3,6,9,12,15,18,21,24,27]:
            beam((*a,z),(*b,z),.22,.25,steel,'Stålbalk')
    for i in range(1,16):
        a,b=Vector((*p,27.39)),Vector((*q,27.39));end=Vector((*r,33.69))
        beam(a.lerp(b,i/16),end,.12,.17,silver,'Spröjs')
        beam(a.lerp(end,i/16),b.lerp(end,i/16),.14,.11,silver,'Spröjs')
    # Full height curtain wall towards the hill, behind the channel-glass corner.
    # Retain the darker panes at ground level and the indoor landings.
    def facade(a,c,dx):
        l=dist(a,c)
        return tuple(v+dx*d/l for v,d in zip(a,(c[1]-a[1],a[0]-c[0]))),tuple(v+dx*d/l for v,d in zip(c,(c[1]-a[1],a[0]-c[0])))
    a,c=facade(main[3],main[4],.155)
    for k in range(5):
        z=.45+k*4.16
        ribbon(a,c,z,z+4.12,26,['#344946','#324848','#354A47','#314543','#415659'] if k<3 else ['#476064','#445A61','#526B76','#506970'],.083,'#596565')
        beam((*a,z),(*c,z),.38,.29,iron,'Stålbalk')
    for j in range(7):
        x,y=Vector(a).lerp(Vector(c),j/7)
        beam((x,y,.17),(x,y,21.39),.325,.33,'#687B79','Stålbalk')
    # Rooftop overhang at the former entrance, gutters and cable-supported struts.
    for i in range(14):
        s,t=i/14,(i+1)/14
        a1=roof(0,s,21.4)
        beam(a1,roof(0,t,23.28),.19,.25,oak)
        # Shared lower chord runs continuously between the end trusses.
        if i%2==0:
            end=Vector((max(1.38,1.3+39.7*t),1.3+55.7*t,17.2))
            beam(end,a1,.22,.21,'#AC9275')
    # Glazed ground floor around the corner, sheltered behind the overhang.
    ribbon(*facade(main[4],main[0],.065),.22,5.84,10,glass,.125,slate)
    ribbon(*facade(main[1],main[2],.062),.25,5.83,16,glass,.114,slate)
    for a,c in zip(main,(main[1:]+[main[0]])):
        if a==main[3] or a==main[2]:continue
        for z in [8.52,11.43,14.18]:
            j,k=facade(a,c,.052)
            beam((*j,z),(*k,z),.05,.043,'#899C9C','Glasram')
    # Corrugated service wing joins the sloping roof of Vattnets väg.
    j,k=facade((69,81),(40,54),.13)
    for z in (4.72,10.03,15.23,19.01):
        ribbon(j,k,z,z+1.12,18,['#3D535C','#374C53','#466372'],.109,'#9CA89F')
    for i in range(19):
        x,y=Vector(j).lerp(Vector(k),i/18)
        beam((x,y,.38),(x,y,20.52),.132,.132,'#B3B7AE','Plåt')
    for a in range(3):
        x,y=Vector(j).lerp(Vector(k),.33+a*.098)
        boxat('Port',x,y,1.94,3.54,.24,3.84,'#545C59',atan2(27,29))
        for z in [.54,1.14,1.74,2.34,2.94,3.54]:
            boxat('Stålram',x-.116,y+.124,z,3.44,.075,.062,'#91968D',atan2(27,29))
    # Narrow translucent roof lantern and sheet-metal coping.
    a,c=facade((69,81),(40,54),-2.85)
    for f in [0,.16,.32,.48,.64,.8]:
        x,y=Vector(a).lerp(Vector(c),f+.072)
        boxat('Plåt',x,y,22.07,6.42,5.1,2.94,'#C0C7BD',atan2(27,29))
        boxat('Takplåt',x,y,23.575,6.46,5.21,.17,'#83908C',atan2(27,29))
    # Framing on the tall triangular greenhouse end.
    for aa,bb,h0,h1 in [(q,r,27.3,33.6),(r,p,33.6,27.3)]:
        a,c=facade(aa,bb,.15)
        ribbon(a,c,6.12,17.93,14,['#48585A','#3F5756','#435757','#3D5458','#485E5C'],.132,'#78827D')
        for z in [9,12,15]:
            beam((*a,z),(*c,z),.21,.22,steel,'Balk')
        for j in range(7):
            x,y=Vector(a).lerp(Vector(c),j/7)
            x1,y1=Vector(a).lerp(Vector(c),(j+1)/7)
            beam((x,y,18.3),(x1,y1,26.99),.106,.102,'#98A4A4','Stag')
        beam((*a,h0),(*c,h1),.29,.29,'#97A4A4','Takplåt')
    # The ground storey connects to the tall glass stair and cedar lift.
    prism('Träpanel',[(54.8,1.23),(66.9,1.23),(86.5,22.8),(77,28.6)],0,5.83,'#B59780')
    prism('Gräs',[(55.7,1.45),(66.8,1.45),(86.3,22.8),(77,28.3)],5.815,5.946,'#6D7845')
    ribbon((58.4,1.18),(64.8,1.18),.18,5.06,3,glass)
    ribbon((67.2,1.46),(85.62,21.64),.4,5.11,14,glass)
    # Plan coordinates converted to a local coordinate system along the bridge.
    A=.831;ca,sa=cos(A),sin(A)
    def loc(u,v,z):return (73+u*ca-v*sa,15+u*sa+v*ca,z)
    def b(tag,u,v,z,w,d,h,c):
        boxat(tag,*loc(u,v,z),w,d,h,c,A)
    def edge(p,q,w,d,c,tag='Träpanel'):beam(loc(*p),loc(*q),w,d,c,tag)
    b('Hiss i trä',13.3,-1.2,12.65,11.4,7.88,25.30,'#B99F8F')
    b('Trappglas',13.3,5.57,12.65,11.36,5.63,25.29,'#3A596B')
    for u in [7.52,19.08]:
        for i in range(6):b('Glasram',u,2.88+i*1.06,12.65,.16,.107,25.3,steel)
        for j in range(8):
            b('Stålram',u,5.51,1.35+j*3.23,.15,5.63,.133,silver)
            edge((u,3.2,1.35+j*3.23),(u,7.94,4.48+j*3.23),.19,.29,timber)
    for z in [5.69,10.12,14.54,18.96,23.4]:b('Träpanel',13.3,-5.17,z,11.41,.102,.127,'#816A60')
    # Exterior fire stair glazing and dark woven screens behind the bridge.
    ribbon((73.07,22.94),(100.2,51.98),5.86,20.23,28,['#534D43','#4F4840','#46453F'],.069,slate,'Sten')
    for h in [6.2,12.41,18.64]:
        edge((11,3.8,h),(48,3.8,h),.31,.27,steel,'Stålbalk')
    for row in [6.35,12.55,18.68]:
        ribbon((73.17,22.85),(100.3,51.89),row,row+1.04,21,glass,.087,slate)
    ribbon((73.12,22.75),(88.14,38.94),.264,5.82,13,glass)
    for k in range(10):
        b('Träspån',13.28,-5.18,2.1+k*2.37,11.31,.11,.08,'#9F8370')
    for k in range(17):
        b('Träspån',7.555,-1.23,6.11+k*1.11,.136,7.77,.057,'#916F5E')
    # External box truss is fully shingled. Only its end is glazed.
    b('Träbro',29.5,-1.2,28.44,59.0,8.04,6.46,'#BAAA9B')
    b('Träundersida',29.5,-1.2,25.18,59.05,8.06,.177,'#735142')
    b('Takplåt',29.5,-1.2,31.715,59.17,8.12,.131,'#52514E')
    for i in range(4):b('Glas',-.067,1.812-i*2.01,28.445,.121,1.968,6.315,['#527893','#5B849D','#6790A9','#375D74'][i])
    for i in range(5):b('Glasram',-.159,2.81-i*2.01,28.44,.162,.083,6.48,iron)
    for h in [25.27,26.24,31.64]:b('Glasram',-.16,-1.21,h,.163,8.10,.134,iron)
    for sign in [-1,1]:
        for z in [25.24,31.62]:b('Takplåt',29.5,-1.2+sign*4.05,z,59.1,.14,.123,steel)
        if not low:
            for i in range(26):
                b('Träspån',29.49,-1.2+sign*4.026,25.39+i*.24,58.98,.039,.037,rng.choice(shingle))
    # Back of the plot rises steeply up to the dome. Basalt rock plinth.
    footprint=[(36,15),(49,5),(54,-1),(67,-4),(88,-4),(77,19),(53,18)]
    prism('Berg',[loc(u,v,0)[:2] for u,v in footprint],0,[4.3,10.1,13.3,16.7,22.4,22,17.1],'#726E64')
    for i in range(8):
        u=62+i*2.92
        h=4+(u-42)*.419
        b('Berg',u,4+4*cos(i/4),h*.51,4.6,6.2,h*1.02,rng.choice(['#756E63','#85796D','#726C61']))
    # The exposed side of the escarpment, tapering to the foot of the stairs.
    cliff=[(38,1.4),(43,3.67),(49,5.48),(54,8.52),(59,12.33),(68,14.61),(75,14.08),(83,14.45),(91,15.38)]
    faces=[];points=[]
    for i,(u,h) in enumerate(cliff):
        for j in range(5):
            v=1-(u-38)*.13-.9*sin(i*1.25+j*.6)
            points.append(loc(u+(0 if not j else rng.uniform(-.88,.8)),v,j*h/4))
    for i in range(len(cliff)-1):
        for j in range(4):
            k=i*5+j
            for ids in [(k,k+5,k+6),(k,k+6,k+1)]:
                plate('Granit',[points[l] for l in ids],rng.choice(['#786E64','#726760','#847666','#655E58','#827B71','#8A8177']))
        k=i*5+4
        plate('Gräs',[points[k],points[k+5],loc(cliff[i+1][0],5,cliff[i+1][1]),loc(cliff[i][0],5,cliff[i][1])],'#646848')
        u,h=cliff[i];v,t=cliff[i+1]
        plate('Granit',[points[k-4],loc(u,5,0),loc(v,5,0),points[k+1]],'#615D56')
        plate('Granit',[loc(u,5,0),loc(u,5,h),loc(v,5,t),loc(v,5,0)],'#6E6A60')
    for j in [0,len(cliff)-1]:
        u,h=cliff[j];k=j*5
        for n in range(4):
            q=[points[k+n],points[k+n+1],loc(u,5,h*(n+1)/4),loc(u,5,h*n/4)]
            plate('Granit',q if j==0 else q[::-1],'#776D62')
    foliage=Random(882)
    # A triangular ramp, with the inclined upper edge under the sphere.
    foot=[(58.95,-5.22),(95.7,-5.22),(76.9,15.2),(59,15.2)]
    ramp=lambda u:31.68+.415*(u-59)
    prism('Träspån',[loc(u,v,0)[:2] for u,v in foot],15.45,[ramp(u) for u,v in foot],'#A78E7B')
    for h in [15.63,20.4,25.14]:
        b('Träfog',77.28,-5.23,h,36.64,.076,.087,'#8E766B')
    edge((59,-5.27,31.73),(95.7,-5.27,ramp(95.7)),.197,.23,iron,'Takplåt')
    if not low:
        for i in range(122):
            z=15.71+i*.253
            x=max(59,59+(z-31.66)/.415)
            if x<95.64:b('Träspån',(95.66+x)*.5,-5.235,z,95.66-x,.04,.044,rng.choice(shingle))
        for i in range(48):
            u=36.3+i*.466;z=1.07+i*.306
            b('Betongsteg',u,-2.31,z,.493,3.71,.32,'#A9A295')
        for v in [-4.064,-.546]:
            edge((36.3,v,2.38),(58.92,v,17.25),.089,.091,silver,'Räcke')
            for n in range(13):
                u=36.30+n*1.864;z=1.07+n*1.224
                edge((u,v,z),(u,v,z+1.14),.054,.054,silver,'Räcke')
    # The stair needs a continuous concrete underside and landings.
    edge((36.05,-2.31,.59),(59.07,-2.31,15.67),3.88,.84,'#897D72','Betong')
    b('Betong',35.8,-2.31,.537,2.52,4.14,1.074,'#857A6D')
    b('Dörr',59,-2.31,17.42,.144,3.83,3.72,'#394243')
    for s in [-1,1]:
        b('Dörrglas',58.909,-2.31+.898*s,17.71,.078,1.635,2.814,'#5C7585')
    b('Betong',58.44,-2.31,15.63,1.73,3.98,.42,'#817973')
    for u in [63,73,83,91]:
        b('Ventil',u,-5.275,19.408,3.42,.156,1.45,slate)
        for k in range(7):b('Ventilgaller',u,-5.364,18.819+k*.19,3.35,.067,.044,steel)
    # Behind the pointed wedge a paved service walk reconnects to the hill.
    # Its outside edge matches the closed rock volume; the slope is cut off
    # at the site boundary so that the island can also be viewed from below.
    bed=[(41,9),(56,1),(65,-4.88),(87,-4.91),(96.8,-5.24),(96.83,4.1),(79.5,20.4),(58,20.6),(49,13.21)]
    prism('Berg',[loc(u,v,0)[:2] for u,v in bed],0,[7.1,13.8,15.56,15.62,16.0,16.1,16.2,15.11,9.12],'#746F63')
    def pathpt(t,v,h):
        return loc(95.7-18.8*t+v*.74,-5.22+20.42*t+v*.676,h)
    plate('Asfalt',[pathpt(t,v,h) for t,v,h in [(0,0,16.38),(0,3.2,16.38),(1,3.2,16.61),(1,0,16.61)]],'#918E84')
    for i in range(16):
        t=i/16;s=t+1/16
        h=16.38+.23*t;k=16.38+.23*s
        plate('Stödmur',[pathpt(t,3.2,0),pathpt(s,3.2,0),pathpt(s,3.2,k),pathpt(t,3.2,h)],['#706A61','#746F64','#736E65'][i%3])
        plate('Stödmur',[pathpt(s,0,0),pathpt(t,0,0),pathpt(t,0,h),pathpt(s,0,k)],'#6B665C')
        plate('Granit',[pathpt(t,0,0),pathpt(s,0,0),pathpt(s,3.2,0),pathpt(t,3.2,0)],'#635F57')
        for z in [.16,1.12]:
            beam(pathpt(t,3.1,h+z),pathpt(s,3.1,k+z),.073,.082,silver,'Räcke')
        beam(pathpt(t,3.1,h),pathpt(t,3.1,h+1.14),.074,.089,steel,'Räcke')
    for t,h in [(0,16.38),(1,16.61)]:
        plate('Granit',[pathpt(t,v,z) for v,z in [(0,0),(3.2,0),(3.2,h),(0,h)]],'#655F53')
    # Horizontal courses continue around the cedar-clad gable.
    for v0,v1 in [(1,2),(2,3)]:
        ua,va=foot[v0];ub,vb=foot[v1]
        for j in range(1,120,1 if not low else 5):
            z=15.45+j*.262
            if z>=ramp(ua):break
            t=min(1.,(ramp(ua)-z)/(ramp(ua)-ramp(ub)))
            if t<.009:continue
            edge((ua+.03,va+.039,z),(ua+(ub-ua)*t+.03,va+(vb-va)*t+.039,z),.051,.049,'#826F64','Träspån')
        edge((ua,va,ramp(ua)),(ub,vb,ramp(ub)),.17,.19,'#6B625A','Plåt')
    # Fractured southern rock face below the wedge. The ground falls away
    # towards the stairs; all facets share vertices along the profile.
    stones=Random(1706)
    shale=['#817970','#81776A','#696159','#736E62','#91867C','#8F8776','#89847B','#736C62','#625D56']
    side=[]
    for i in range(24):
        u=56.75+1.715*i
        factor=min(1.,.04+i*.166,.07+(23-i)*.32)
        outer=-5.15-factor*(9.74+.84*sin(i*.713)+stones.uniform(-.63,.67))
        h=15.69+stones.uniform(-.1,.42)
        row=[]
        for j,(d,y) in enumerate([(0,0),(.08,.15),(.20,.42),(.38,.57),(.49,.72),(.64,.88),(.83,.96),(1.,1.)]):
            a=u+(stones.uniform(-.49,.49) if 0<j<7 else 0)
            v=outer+(-4.84-outer)*d+(stones.uniform(-.46,.46) if 0<j<7 else 0)
            z=h*y+(stones.uniform(-.89,.83) if 0<j<7 else 0)
            row.append(loc(a,v,z))
        side.append(row)
    for i,(l,r) in enumerate(zip(side,side[1:])):
        for j in range(7):
            a,c,t,s=l[j],r[j],r[j+1],l[j+1]
            pal=shale if j<5 or i%4==1 else ['#788142','#657139','#74744A','#899350']
            for face in [[a,c,s],[c,t,s]] if (j+i)%2 else [[a,c,t],[a,t,s]]:
                plate('Granit' if pal==shale else 'Gräs',face,stones.choice(pal))
        aa=loc(56.75+i*1.715,-4.84,0);cc=loc(56.75+(i+1)*1.715,-4.84,0)
        plate('Granit',[aa,cc,r[0],l[0]],'#73695F')
        plate('Granit',[cc,aa,l[-1],r[-1]],'#776C61')
        if i not in (2,3,7,9,10,14,16,19,20):continue
        for k in range(6):
            center=Vector(l[6]).lerp(Vector(r[6]),foliage.random())
            rr=foliage.uniform(.49,1.67)
            leaf=foliage.choice(['#536441','#738147','#4D6238','#657641'])
            if k<3 or not low:sphere('Buske',center,(rr,rr,rr*1.1),leaf)
        if not low:
            j=stones.randint(1,4)
            x=Vector(l[j]);y=Vector(r[j]);z=Vector(r[j+1])
            tip=x.lerp(y,.48)+Vector((.35,-.3,.22))
            plate('Granit',[x,y,tip],stones.choice(shale))
            plate('Granit',[tip,y,z],stones.choice(shale))
            plate('Granit',[tip,z,x],stones.choice(shale))
    for j in (0,-1):
        for i in range(7):
            p=[side[j][i],side[j][i+1],(*side[j][-1][:2],0)]
            plate('Granit',p[::-1] if j==0 else p,stones.choice(shale))
    # Triangulated geodesic sphere. VBK's external diameter is 26.4 m.
    bm=bmesh.new();bmesh.ops.create_icosphere(bm,subdivisions=2,radius=13.2)
    bm.normal_update()
    centre=Vector(loc(71.1,4.47,42.99))
    def point(v):return centre+v.co
    for face in bm.faces:
        p=[point(v) for v in face.verts]
        tone=rng.choice(shingle)
        plate('Cederträ',p,tone)
        if low:continue
        a,m,b1=sorted(p,key=lambda q:q.z)
        count=round((b1.z-a.z)/.26)
        for i in range(1,count):
            z=a.z+i*(b1.z-a.z)/count
            def hit(t,u):return t.lerp(u,(z-t.z)/(u.z-t.z))
            left=hit(a,b1);right=hit(a,m) if z<m.z else hit(m,b1)
            if (right-left).length<.2:continue
            v=face.normal*.016
            rise=(Vector((0,0,1))-face.normal*face.normal.z).normalized()*.04
            points=[left+v,right+v,right+v+rise,left+v+rise]
            if ((right-left).cross(rise)).dot(face.normal)<0:points.reverse()
            plate('Cederträ',points,rng.choice(['#776456','#816B5C','#897263','#A7856A']))
    for e in bm.edges:
        a,b1=map(point,e.verts)
        if max(a.z,b1.z)>31:beam(a,b1,.147,.147,'#493E38','Plåtfals')
    bm.free()
    # Pivot under the building, centre of its bounding rectangle.
    verts,faces,cols=start.__globals__['current']
    v=np.asarray(verts);cx,cy=((v.max(0)+v.min(0))/2)[:2]
    verts[:]=[(x-cx,y-cy,z) for x,y,z in verts]
science_centre()

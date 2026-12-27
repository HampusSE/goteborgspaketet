# Procedural exteriors. Local X runs along a facade, local -Y points out.
def heritage():
    from random import Random
    from math import pi, cos, sin, sqrt, atan2, tau, hypot
    from mathutils import Vector
    rand = Random(1698)
    batch = {}
    def flush():
        for (name, c), (v, f) in batch.items():
            mesh(name, v, f, c)
        batch.clear()

    def add(name, c, pts, faces):
        v,f=batch.setdefault((name,c),([],[]))
        offset=len(v)
        v.extend(tuple(p) for p in pts)
        f.extend(tuple(offset+i for i in face) for face in faces)

    def shell(name,c,first,last):
        # first loop faces away from the second
        n=len(first)
        faces=[tuple(range(n)),tuple(reversed(range(n,n*2)))]
        for i in range(n):
            j=(i+1)%n
            faces.append((j,i,n+i,n+j))
        add(name,c,first+last,faces)

    def frame(angle=0,x=0,y=0):
        u,v=cos(angle),sin(angle)
        return lambda X,Y,Z:(x+X*u-Y*v,y+X*v+Y*u,Z)
    W=frame()
    def panel(F,name,c,outline,y,d):
        a,b=y-d/2,y+d/2
        shell(name,c,[F(x,a,z) for x,z in outline],[F(x,b,z) for x,z in outline])
    def rect(F,name,c,x,y,z,w,d,h):
        a,b=x-w/2,x+w/2
        panel(F,name,c,[(a,z-h/2),(b,z-h/2),(b,z+h/2),(a,z+h/2)],y,d)
    def line(name,c,p,q,r,n=5):
        a,b=Vector(p),Vector(q)
        axis=(b-a).normalized()
        u=axis.orthogonal().normalized()*r
        v=u.cross(axis)
        offsets=[u*cos(tau*i/n)+v*sin(tau*i/n) for i in range(n)]
        shell(name,c,[a+s for s in offsets],[b+s for s in offsets])
    def trace(name,c,pts,r,n=5):
        for a,b in zip(pts,pts[1:]):
            line(name,c,a,b,r,n)
    def disk(F,name,c,x,y,z,r,d,n=20):
        line(name,c,F(x,y-d/2,z),F(x,y+d/2,z),r,n)
    def lathe(name,c,rows,n=24):
        for (r,z),(s,h) in zip(rows,rows[1:]):
            shell(name,c,*[[(rad*cos(-tau*i/n),rad*sin(-tau*i/n),height) for i in range(n)] for rad,height in [(r,z),(s,h)]])
    def finial(F,x,y,z,c):
        line('Spira',c,F(x,y,z-.1),F(x,y,z+.91),.023)
        line('Spirfot',c,F(x,y,z-.08),F(x,y,z+.2),.069,8)
        sphere('Kula',F(x,y,z+.27),(.106,.106,.112),c)

    start('Skansen Lejonet')
    mortar='#BBB2A6'
    stone=['#4E4745','#5C534C','#493E3C','#706359','#654E43','#514F50','#7B665B','#3E3D41']
    slate='#677178'
    coal='#282B30'
    gold='#F2BE54'
    brass='#BD8030'
    copper='#458078'

    # Fragment the facade into clipped Voronoi cells. Each cell has a shallow
    # shoulder and a broad face, leaving a visible bed of lime mortar.
    def rubble(F,w,z,h,step,curve=0):
        rows=round(h/step)
        cols=round(w/(step*1.32))
        dz,dx=h/rows,w/cols
        sites={(i,j):((j+(i%2)*.34+rand.uniform(.04,.77))*dx-w/2,
                      z+(i+rand.uniform(.08,.94))*dz)
               for i in range(-1,rows+1) for j in range(-1,cols+1)}
        def project(u,v,t):
            if curve:
                return F((curve+t)*sin(u/curve),-(curve+t)*cos(u/curve),v)
            return F(u,-t,v)
        for (i,j),(x,y) in sites.items():
            shape=[(-w/2,z),(w/2,z),(w/2,z+h),(-w/2,z+h)]
            for a in range(i-2,i+3):
                for b in range(j-2,j+3):
                    if (a,b) not in sites or (a==i and b==j) or not shape:continue
                    X,Y=sites[a,b]
                    A,B=X-x,Y-y
                    C=(A*(x+X)+B*(y+Y))/2
                    ring=[]
                    for (u,v),(U,V) in zip(shape,shape[1:]+shape[:1]):
                        l=A*u+B*v-C
                        r=A*U+B*V-C
                        if l<=0:ring.append((u,v))
                        if (l<0<r) or (r<0<l):
                            t=l/(l-r)
                            ring.append((u+(U-u)*t,v+(V-v)*t))
                    shape=ring
            n=len(shape)
            if n<3:continue
            if abs(sum(u*V-U*v for (u,v),(U,V) in zip(shape,shape[1:]+shape[:1])))<.016:continue
            cx=sum(q[0] for q in shape)/n
            cy=sum(q[1] for q in shape)/n
            d=rand.uniform(.044,.122)
            vs=[project(cx+(u-cx)*scale,cy+(v-cy)*scale,t) for t,scale in [(d,.884),(-.036,.991)] for u,v in shape]
            faces=[tuple(range(n))]+[((k+1)%n,k,n+k,n+(k+1)%n) for k in range(n)]
            if globals().get('low',False):
                # Distant masonry keeps the polygon outlines and colour, omitting hidden shoulders.
                vs=[project(cx+(u-cx)*.957,cy+(v-cy)*.957,.038 if curve else .017) for u,v in shape]
                faces=[tuple(range(n))]
            add('Bruten natursten',rand.choice(stone),vs,faces)

    # Four pointed outworks beneath the round tower
    lathe('Kärntorn',mortar,[(10.6,0),(10.6,18.05)],48)
    lathe('Takfot',stone[3],[(10.6,17.8),(11.18,18.33)],48)
    lathe('Band',stone[2],[(10.97,18.18),(11.32,18.42)],48)
    lathe('Plåttak',slate,[(11.39,18.42),(.91,24.14)],48)
    lathe('Krön',coal,[(1.05,24.1),(.85,24.54)],12)
    for i in range(72):
        F=frame(i*tau/72)
        line('Fals','#8E9396',F(11.39,0,18.45),F(.91,0,24.17),.042,4)
        rect(F,'Takfot',stone[3],0,-10.65,17.66,.47,.59,.56)
    rubble(frame(),tau*10.6,6.32,11.38,.643,10.6)
    for i in range(16):
        F=frame(i*pi/8,10.6*sin(i*pi/8),-10.6*cos(i*pi/8))
        def embrasure(x,z,w,h,door=False):
            top=z+h
            ring=[(x+w*cos(j*pi/10),top+w*sin(j*pi/10)) for j in range(11)]
            panel(F,'Port' if door else 'Kanonport','#322B24' if door else '#171D23',[(x-w,z),(x+w,z)]+ring,-.156,.12)
            for k in range(14):
                a=k*pi/14+.012
                b=(k+1)*pi/14-.012
                r=w+rand.uniform(.33,.51)
                panel(F,'Valvsten',rand.choice(stone),[(x+rad*cos(t),top+rad*sin(t)) for rad,t in [(w,a),(r,a),(r,b),(w,b)]],-.2,.28)
            for s in [-1,1]:
                rect(F,'Omfattning',stone[1],x+s*(w+.15),-.2,z+h/2,.32,.28,h)
            rect(F,'Solbänk',stone[3],x,-.21,z,2*w+.8,.48,.16)
            for j in range(-1,2):
                u=j*w/3
                rect(F,'Galler',coal if door else '#505255',x+u,-.24,z+(h+sqrt(w*w-u*u))/2,.045,.045,h+sqrt(w*w-u*u))
            for v in [.22]:
                rect(F,'Tvärjärn','#515353',x,-.25,z+h*v,w*2,.056,.067)

        if i%2==0:
            embrasure(0,9.23,1.22,.72)
        else:
            embrasure(0,13.85,.974,.57)
    # A thin eaves rim against the thicker cornice.
    lathe('Takplåt','#4A4D50',[(11.452,18.417),(11.452,18.508)],64)
    for j in range(4):
        F=frame(j*pi/2)
        per=[(-12,-12),(0,-16),(12,-12)]
        outer=[(-12.4,-12.4),(0,-16.46),(12.4,-12.4)]
        crest=[(-8.98,-8.98),(0,-11.88),(8.98,-8.98)]
        def lay(name,c,first,z,last,Z):
            shell(name,c,[F(x,y,Z) for x,y in last+[(0,0)]],[F(x,y,z) for x,y in first+[(0,0)]])
        lay('Bastion','#958D84',per,0,per,5.67)
        lay('Takplåt',coal,outer,5.65,crest,7.53)
        rect(F,'Skorsten',coal,0,-12.05,8.13,1.05,1.08,1.61)
        rect(F,'Skorstenshuv',slate,0,-12.05,8.95,1.27,1.3,.24)
        for p,q in zip(per,per[1:]):
            x,y,_=F(*p,0)
            X,Y,_=F(*q,0)
            G=frame(atan2(Y-y,X-x),(x+X)/2,(y+Y)/2)
            rubble(G,hypot(X-x,Y-y),.009,5.645,.759)
            for i in [-1,0,1]:
                door=j==0 and p[0]==0 and i==0
                x=i*3.86
                h=2.16 if door else 2.98
                w=1.02 if door else .83
                panel(G,'Port' if door else 'Glugg','#553427' if door else coal,[(-w+x,.07 if door else 2.31),(w+x,.07 if door else 2.31)]+[(x+w*cos(t*pi/10),h+w*sin(t*pi/10)) for t in range(11)],-.14,.13)
                if door:
                    for side in [-1,1]:
                        rect(G,'Portblad','#704735',side*.493,-.229,1.112,.946,.078,2.081)
                        for dz in [.37,1.82]:
                            rect(G,'Gångjärn',coal,side*.723,-.283,dz,.506,.063,.118)
                        disk(G,'Portvred',gold,side*.177,-.301,1.071,.066,.079,8)
                else:
                    for u in [-.42,0,.42]:
                        rect(G,'Galler',slate,x+u,-.231,2.943,.058,.081,1.21)
                trace('Valv',stone[3],[G(x+(w+.11)*cos(t*pi/8),-.17,h+(w+.11)*sin(t*pi/8)) for t in range(9)],.144)
            for i in range(-4,5):
                rect(G,'Skytteglugg',coal,i*1.35,-.1,4.88,.51,.1,.39)
        # Hipped outwork ridge and standing seams
        for sign in [-1,1]:
            for k in range(14):
                u=k/14
                line('Takfals','#45454A',F(sign*12.4*u,-16.46+4.06*u,5.668),F(sign*8.98*u,-11.88+2.9*u,7.549),.031,4)
    # Heraldic figure, silhouette with a raised sword
    for s in [-1,1]:
        trace('Bakben',coal,[(s*.64,0,24.39),(s*.48,0,24.99),(0,0,25.6)],.196)
        trace('Framben',coal,[(0,s*.14,26.37),(.6,s*.23,26.26+s*.23),(1.04,s*.16,26.71+s*.23)],.154)
    sphere('Kropp',(0,0,25.95),(.49,.39,.91),coal)
    sphere('Man',(0,0,27.04),(.58,.47,.58),coal)
    for s in [-1,1]:
        disk(frame(),'Öga',gold,.32,s*.345,27.191,.062,.1,8)
        sphere('Tass',(s*.68,0,24.562),(.343,.239,.158),coal)
        sphere('Öra',(-.218,s*.27,27.443),(.145,.147,.194),coal)
    # Blue shield slung from the lower forepaw, three gold crowns
    panel(W,'Sköld','#25487A',[(.65,25.789),(.792,24.931),(1.013,24.61),(1.421,25.193),(1.53,26.123),(1.25,26.174),(1.136,26.471),(.978,26.471),(.893,26.186),(.65,26.159)],-.142,.173)
    for x,z in [(.889,25.859),(1.31,25.858),(1.086,25.451)]:
        panel(W,'Guldkrona',gold,[(x-.082,z-.087),(x+.081,z-.087),(x+.131,z+.069),(x+.034,z+.022),(x,z+.111),(x-.041,z+.022),(x-.13,z+.069)],-.243,.047)
    for s in [-1,1]:
        for j in range(4):
            sphere('Man',(-.402+.056*j,s*.251,27.18-.192*j),(.201,.231,.264),coal)
    sphere('Svansspets',(-.924,0,26.791),(.162,.11,.21),coal)
    sphere('Nos',(.48,0,27.02),(.31,.28,.23),coal)
    trace('Svans',coal,[(-.33,0,25.69),(-1,0,25.46),(-1.28,0,25.92),(-1.19,0,26.57),(-.95,0,26.8)],.095)
    trace('Svärd',slate,[(1.06,0,26.36),(.699,0,28.963)],.071)
    line('Parerstång',gold,(.69,0,27.03),(1.34,0,27.03),.051)
    lathe('Krona',gold,[(.24,27.45),(.4,27.81)],8)
    for i in range(6):
        F=frame(i*pi/3)
        sphere('Kronspets',F(.36,0,27.86),(.084,.084,.162),gold)
    flush()

    lime='#B9A784'
    white='#DCCDAD'
    glass='#415263'
    brick='#AB4834'
    trim='#77392F'
    teal='#75AAA0'
    def arch(F,x,w,z,h,top,color,edge,point=False,bars=0,y=-.06):
        outline=[(x-w,z),(x+w,z)]
        def profile(t):
            return h+(top-h)*(sqrt(1-t*t) if not point else sqrt(1-abs(t)))
        for j in range(13):
            t=cos(pi*j/12)
            outline.append((x+w*t,profile(t)))
        panel(F,'Valvglas' if color==glass else 'Valv',color,outline,y,.086)
        trace('Omfattning',edge,[F(u,y-.089,v) for u,v in outline[1:]+outline[:2]],min(.16,w*.094),4)
        for k in range(1,bars+1):
            t=2*k/(bars+1)-1
            r=profile(t)
            rect(F,'Spröjs',edge,x+t*w,y-.114,(z+r)/2,.077,.081,r-z)
        if bars:
            for k in [1,2,3]:
                rect(F,'Tvärpost',edge,x,y-.119,z+(h-z)*k/3,w*2,.087,.089)
    def gable(F,w,d,z,r,c,roof):
        panel(F,'Hus',c,[(-w,0),(w,0),(w,z),(0,r),(-w,z)],0,2*d)
        panel(F,'Takplåt' if roof not in ('#9F5137','#983F28') else 'Tegelpannor',roof,[(-w-.24,z-.18),(0,r),(w+.24,z-.18),(w+.24,z+.15),(0,r+.33),(-w-.24,z+.15)],0,2*d+.51)
        rect(F,'Fot',stone[1],0,0,.37,w*2+.24,d*2+.23,.74)
        for s in [-1,1]:
            rect(F,'Takfot',roof,s*w,0,z,w*.064,2*d+.49,.28)
    def cross(x,y,z):
        line('Kors',gold,(x,y,z-.24),(x,y,z+1.31),.092)
        line('Kors',gold,(x-.51,y,z+.84),(x+.51,y,z+.84),.092)
    def clock(F,h,r,c):
        disk(F,'Urram',brass,0,-.17,h,r+.136,.39,24)
        disk(F,'Urtavla',c,0,-.41,h,r,.12,24)
        for k in range(12):
            u,v=cos(pi*k/6),sin(pi*k/6)
            line('Timmar',gold,F(.76*r*u,-.51,h+.76*r*v),F(.95*r*u,-.51,h+.95*r*v),.071)
        trace('Visare',gold,[F(-.46*r,-.56,h+.3*r),F(0,-.56,h),F(.36*r,-.56,h+.68*r)],.095)
    def spire(x,y,z,r,h,c,n=8):
        def loop(R,H):
            return [(x+R*cos(tau*j/n+pi/n),y+R*sin(tau*j/n+pi/n),H) for j in range(n)]
        shell('Spira plåt',c,loop(.073,z+h),loop(r,z))
        for p in loop(r,z):
            line('Kantfals',teal,p,(x,y,z+h),min(.071,.058*r),4)
        sphere('Kula',(x,y,z+h),(.158,.158,.18),gold)

    start('Göteborgs domkyrka')
    A=frame()
    zinc='#435E56'
    def tier(x,y,w,d,z,t,c):
        rect(A,'Tegelbyggnad',c,x,y,(z+t)/2,w*2,d*2,t-z)
        for dz,ext,h,col in [(.74,.24,.31,lime),(.18,.46,.39,white),(-.14,.55,.18,zinc)]:
            rect(A,'Gesims',col,x,y,t-dz,w*2+ext*2,d*2+ext*2,h)
    # East is local +Y. The choir returns in a semicircle and the north
    # chapel projects into the angle between the choir and the transept.
    R=11
    Y=20.65
    TW=18.45
    tier(0,(Y-24)*.5,R,(Y+24)*.5,0,16.9,lime)
    tier(0,3,TW,6.6,0,17,lime)
    tier(0,-19.8,11.86,5.6,0,20.44,lime)
    rect(A,'Stensockel',stone[1],0,(Y-24)*.5,.44,22.26,Y+24,.88)
    rect(A,'Stensockel',stone[1],0,3,.44,2*TW+.21,13.412,.88)
    # Half-circle coursing and projecting horizontal cornices.
    def choir_layer(tag,c,r0,r1,h0,h1):
        def loop(r,h):
            return [(r*cos(j*pi/48),Y+r*sin(j*pi/48),h) for j in range(49)]
        shell(tag,c,loop(r1,h1),loop(r0,h0))
    choir_layer('Tegelkor',lime,R,R,0,16.9)
    choir_layer('Stensockel',stone[1],11.13,11.13,0,.881)
    choir_layer('Gesims',white,11.03,11.36,16.032,16.456)
    choir_layer('Gesims',white,11.46,11.46,16.534,16.913)
    choir_layer('Kopparplåt',zinc,11.542,11.542,16.916,17.126)
    choir_layer('Tegelattika',lime,11.166,11.166,17.123,18.336)
    choir_layer('Avtäckningsplåt',white,11.246,11.243,18.337,18.595)
    choir_layer('Kopparplåt',zinc,10.994,.095,18.544,20.873)
    for k in range(25):
        a=k*pi/24
        line('Kopparfals','#5B7669',(10.992*cos(a),Y+10.992*sin(a),18.568),(.086*cos(a),Y+.086*sin(a),20.882),.034,4)
    line('Takhuv',zinc,(0,Y,20.781),(0,Y,21.332),.362,16)
    panel(A,'Takplåt',zinc,[(-10.992,18.231),(10.992,18.231),(0,20.874)],(Y-14.365)/2,Y+14.365)
    rect(A,'Attika',lime,0,(Y-14.2)/2,17.752,22.306,Y+14.2,1.329)
    for side in [-1,1]:
        rect(A,'Takplåt',white,side*11.011,(Y-14.2)/2,18.465,.461,Y+14.2,.261)
        for k in range(36):
            line('Ståndfals','#60776A',(side*11.01,Y-k*.982,18.248),(0,Y-k*.982,20.912),.034,4)
    gable(frame(pi/2,0,3),6.43,TW-.055,17.21,20.714,lime,zinc)
    def oculus(F,u,z,r,d=0):
        disk(F,'Omfattning',white,u,-.091-d,z,r+.137,.21,24)
        disk(F,'Fönsterglas',glass,u,-.202-d,z,r,.092,24)
        for j in range(6):
            a=pi*j/6
            line('Spröjs',slate,F(u+r*cos(a),-.273-d,z+r*sin(a)),F(u-r*cos(a),-.273-d,z-r*sin(a)),.03,4)
        trace('Ring',slate,[F(u+r*.586*cos(j*pi/12),-.281-d,z+r*.586*sin(j*pi/12)) for j in range(25)],.042,4)
    def bay(F,u,curve=False):
        # Shallow brick reveals in front of the rectangular sashes.
        dw=1.967
        a=.186 if curve else .076
        outline=[(u-dw,.901),(u+dw,.901)]+[(u+dw*cos(j*pi/12),10.048+dw*sin(j*pi/12)) for j in range(13)]
        panel(F,'Tegelvalv','#A08F72',outline,a-.151,a*2+.079)
        trace('Valvkant','#907D61',[F(u+dw*cos(j*pi/12),-.229,10.048+dw*sin(j*pi/12)) for j in range(13)],.064,4)
        rect(F,'Fönsterkarm','#63594A',u,-.227,5.577,2.77,.135,6.863)
        rect(F,'Fönsterglas',glass,u,-.31,5.571,2.49,.081,6.627)
        for j in range(-3,4):
            rect(F,'Spröjs',slate,u+j*.311,-.371,5.565,.107 if j%2==0 else .046,.084,6.627)
        for j in range(-4,5):
            rect(F,'Tvärpost',slate,u,-.389,5.564+j*.692,2.512,.076,.054 if j%3 else .117)
        rect(F,'Solbänk',white,u,-.293,2.107,3.027,.417,.193)
        for side in [-1,1]:
            rect(F,'Konsol',white,u+side*1.14,-.262,1.873,.292,.386,.333)
        oculus(F,u,14.119,1.033,.068)
    for k in range(5):
        a=(k+.5)*pi/5
        bay(frame(a+pi/2,R*cos(a),Y+R*sin(a)),0,True)
    for k in [0,2,3,5]:
        a=pi*k/5
        line('Stuprör',zinc,(11.237*cos(a),Y+11.237*sin(a),.294),(11.237*cos(a),Y+11.237*sin(a),16.7),.112,8)
    for side_sign in [-1,1]:
        G=frame(side_sign*pi/2,side_sign*R,0)
        for u in [-11.56,-6.37,12.316,17.899]:
            bay(G,side_sign*u)
        for y in [-3.6,9.6]:
            G=frame(pi if y>0 else 0,side_sign*14.77,y)
            for x in [-1.794,1.794]:
                arch(G,x,1.054,6.738,10.497,11.657,glass,slate,False,3)
                oculus(G,x,14.058,.923)
                rect(G,'Källarfönster',glass,x,-.093,3.28,1.96,.21,1.927)
                for u in [-.488,0,.488]:
                    rect(G,'Spröjs',slate,x+u,-.234,3.25,.065,.09,1.966)
        G=frame(side_sign*pi/2,side_sign*TW,3)
        rect(G,'Fris',white,0,-.099,13.662,11.113,.296,2.841)
        rect(G,'Port',coal,0,-.156,3.107,3.313,.325,5.622)
        for sign in [-1,1]:
            rect(G,'Spegeldörr','#624638',sign*.838,-.341,3.106,1.477,.121,5.387)
            arch(G,sign*4.039,1.153,1.006,6.22,7.597,'#AC9978',white)
            line('Vindskiva',white,G(0,-.297,20.872),G(6.719*sign,-.297,17.281),.133)
        rect(G,'Överljus',glass,0,-.226,7.421,3.474,.241,1.906)
        rect(G,'Gesims',white,0,-.307,6.19,4.163,.464,.351)
        disk(G,'Gavelglas',glass,0,-.243,18.521,.778,.182,20)
    # Northern addition, hipped drum and copper dome.
    X,J=-13.601,12.116
    tier(X,J,2.827,2.656,0,5.702,lime)
    line('Koppartrumma',zinc,(X,J,5.761),(X,J,6.436),2.581,24)
    for j in range(16):
        a=tau*j/16
        G=frame(a,X,J)
        rect(G,'Ventil',coal,0,-2.564,6.086,.623,.081,.341)
    rings=[(2.777*cos(j*pi/16),6.408+2.199*sin(j*pi/16)) for j in range(8)]+[(.19,8.607)]
    for (r,z),(r2,z2) in zip(rings,rings[1:]):
        shell('Kopparkupol','#688E7A',*[[ (X+u*cos(-k*tau/32),J+u*sin(-k*tau/32),v) for k in range(32)] for u,v in [(r,z),(r2,z2)]])
    for k in range(16):
        trace('Kopparfals',zinc,[(X+r*cos(k*pi/8),J+r*sin(k*pi/8),z+.033) for r,z in rings],.037,4)
    finial(frame(0,X,J),0,0,8.61,zinc)
    for G in [frame(-pi/2,X-2.827,J),frame(pi,X,J+2.656)]:
        rect(G,'Fönsterglas',glass,0,-.063,2.621,1.91,.158,2.893)
        for j in [-1,0,1]:
            rect(G,'Spröjs',slate,j*.48,-.198,2.621,.055,.148,2.892)
        for j in range(-2,3):
            rect(G,'Spröjs',slate,0,-.204,2.621+j*.486,1.911,.091,.063)
    for s in [-1,1]:
        side=frame(s*pi/2,s*11.86,-19.8)
        for u in [-2.4,2.4]:
            for z,h in [(4.1,4.52),(10.55,4.61),(17.16,2.71)]:
                rect(side,'Omfattning',white,u,-.094,z,2.78,.24,h+.45)
                rect(side,'Ruta',glass,u,-.24,z,2.36,.1,h)
                for i in [-1,0,1]:
                    rect(side,'Spröjs',slate,u+.59*i,-.309,z,.081,.087,h)
                for i in [-2,-1,0,1,2]:
                    rect(side,'Tvärstag',slate,u,-.315,z+i*h/6,2.41,.086,.084)
                rect(side,'List',white,u,-.214,z+h*.5+.29,3.05,.478,.29)
        rect(side,'Gesims',white,0,-.116,14.4,11.23,.51,.51)
        for F in [frame(0,0,-25.4)]:
            for x in [s*8.46]:
                for z in [2,9]:
                    rect(F,'Karm',white,x,-.093,z+2.18,2.48,.24,4.74)
                    rect(F,'Glas',glass,x,-.235,z+2.18,2.06,.08,4.39)
                    for k in [-1,0,1]:
                        rect(F,'Post',lime,x+k*.51,-.3,z+2.18,.065,.09,4.39)
                    for k in range(1,6):
                        rect(F,'Regel',lime,x,-.305,z+k*.71,2.06,.09,.052)
                    rect(F,'Fönsterbleck',white,x,-.193,z,2.71,.56,.27)
    F=frame(0,0,-25.4)
    arch(F,0,1.98,.14,7.17,9.25,'#4A3529',white)
    rect(F,'Trappa',stone[3],0,-1.7,.186,14,4.2,.372)
    for x in [-5.68,-3.84,3.84,5.68]:
        for h,r,z,c in [(1.52,1,1.12,stone[1]),(.44,.94,2,white),(10.46,.79,7.41,white),(.52,.92,12.61,lime),(.32,1,13,white)]:
            line('Kolonn',c,F(x,-1.98,z-h/2),F(x,-1.98,z+h/2),r,16)
    rect(F,'Fris',white,0,-1.59,14.18,13.62,3.5,2.13)
    for y,c,w,h in [(-1.75,white,7.22,18.74),(-3.59,lime,6.1,18.12)]:
        panel(F,'Fronton',c,[(-w,15.1),(w,15.1),(0,h)],y,3.71 if y>-3 else .22)
    disk(F,'Rundel',glass,0,-.2,19.36,.63,.24)
    for x in [-8.654,8.654]:
        rect(F,'Fönsterbleck',white,x,-.135,17.625,2.32,.37,.201)
        rect(F,'Ruta',glass,x,-.162,18.619,2.139,.331,1.822)
        for u in [-.513,0,.513]:
            rect(F,'Spröjs',slate,x+u,-.364,18.619,.068,.094,1.822)
        for v in [-.404,.404]:
            rect(F,'Tvärjärn',slate,x,-.364,18.619+v,2.143,.091,.092)
        trace('Fönsterkrön',white,[F(x-1.4,-.23,6.417),F(x,-.23,7.251),F(x+1.4,-.23,6.417)],.148,4)
        for k in range(-5,6):
            rect(F,'Räcke',zinc,x+k*.518,-.091,21.111,.087,.104,.863)
        rect(F,'Ledstång',zinc,x,-.091,21.543,5.494,.154,.134)
    # Frieze and fluted supporting columns on the main portico
    for x in [-5.68,-3.84,3.84,5.68]:
        for j in range(10):
            a=tau*j/10
            line('Kannelyr','#D1C8B3',F(x+.783*cos(a),-1.98+.783*sin(a),2.264),F(x+.783*cos(a),-1.98+.783*sin(a),12.386),.037,4)
    for k in range(-4,5):
        for u in [-.148,0,.148]:
            rect(F,'Triglyf',lime,k*1.497+u,-3.357,14.16,.077,.089,1.57)
    for s in [-1,1]:
        line('Frontonlist',white,F(0,-3.712,18.761),F(7.23*s,-3.712,15.123),.198,5)
        for z in [2.41,5.581]:
            rect(F,'Dörrspegel','#765444',s*.953,-.184,z,1.49,.114,2.367)
        disk(F,'Handtag',brass,s*.202,-.253,3.483,.111,.149,8)
    for j in range(11):
        a=j*pi/10
        line('Överljus',slate,F(0,-.196,7.17),F(1.914*cos(a),-.196,7.17+1.94*sin(a)),.067,4)
    cy=-19.64
    tier(0,cy,5.65,5.65,20,35.6,lime)
    # Clipped corners on the bell stage with a balustraded terrace and four pediments
    patina='#507466'
    def drum(w,r,h):
        return [(x,y+cy,h) for x,y in [(-r,-w),(r,-w),(w,-r),(w,r),(r,w),(-r,w),(-w,r),(-w,-r)]]
    shell('Kopparplåt',zinc,drum(4.52,2.973,45.02),drum(4.52,2.973,35.81))
    for z in [36.18,36.73,44.317,45.265]:
        shell('Kopparband',patina,drum(4.91,3.126,z+.124),drum(4.806,3.096,z-.175))

    for i in range(4):
        t=i*pi/2
        F=frame(t,5.65*sin(t),cy-5.65*cos(t))
        arch(F,0,1.18,28,31.54,32.77,coal,white)
        for k in range(7):
            rect(F,'Jalusi',slate,0,-.156,28.28+.5*k,2.32,.19,.15)
        for s in [-1,1]:
            rect(F,'Ljudlucka',coal,s*2.52,-.092,30,.83,.22,3.52)
            rect(F,'Pilaster',white,s*5.15,-.109,27.87,.81,.28,14.5)
        for x in [-4,-3,-2,-1,0,1,2,3,4]:
            rect(F,'Tandsnitt',white,x,-.217,34.431,.369,.434,.599)
        rect(F,'Tornfönster',slate,0,-.144,23.201,1.485,.319,3.475)
        rect(F,'Tornpost',white,0,-.329,23.201,.114,.131,3.475)
        G=frame(t,4.52*sin(t),cy-4.52*cos(t))
        clock(G,41.628,1.599,coal)
        rect(G,'Luckram',patina,0,-.17,38.522,3.421,.36,2.817)
        rect(G,'Urtavlans lucka',coal,0,-.419,38.627,2.745,.182,2.252)
        for k in range(6):
            rect(G,'Jalusi',zinc,0,-.551,37.78+k*.321,2.703,.133,.153)
        panel(G,'Fronton',zinc,[(-3.33,44.011),(3.33,44.011),(0,45.972)],-.39,.919)
        trace('Kopparlist',patina,[G(-3.429,-.945,44.053),G(0,-.945,46.096),G(3.429,-.945,44.053)],.133)
        finial(G,0,-.959,46.121,gold)
        for k in range(-10,11):
            rect(G,'Räcke',patina,k*.531,-.896,36.47,.112,.127,1.07)
        rect(G,'Ledstång',patina,0,-.896,36.981,11.145,.192,.189)

        for x in [-2.734,2.734]:
            rect(G,'Post',patina,x,-.18,40.44,.643,.676,8.48)
            rect(G,'Kapitäl',zinc,x,-.35,43.406,.861,.712,.318)
            rect(G,'Kopparfot',zinc,x,-.351,37.416,.861,.67,.614)
        C=frame(t+pi/4,5.312*sin(t+pi/4),cy-5.312*cos(t+pi/4))
        disk(C,'Rundel',coal,0,-.084,42.785,.51,.122)
        for u in [-.671,.671]:
            rect(C,'List',patina,u,-.091,40.21,.167,.213,7.53)
    # Ribbed copper cupola and matching domed lantern roof
    def dome(z,r,h):
        profile=[(r,z),(r*.959,z+.179*h),(r*.919,z+.421*h),(r*.79,z+.692*h),(r*.609,z+.882*h),(r*.337,z+h)]
        for (u,H),(v,Z) in zip(profile,profile[1:]):
            rings=[[(R*cos(-tau*j/24),cy+R*sin(-tau*j/24),ht) for j in range(24)] for R,ht in [(u,H),(v,Z)]]
            shell('Kopparkupol',patina,*rings)
        for k in range(16):
            trace('Kopparfals','#709586',[(R*cos(k*pi/8),cy+R*sin(k*pi/8),ht) for R,ht in profile],.067,4)
    dome(45.29,5.18,4.838)
    line('Lanternin',zinc,(0,cy,49.94),(0,cy,53.174),1.746,8)
    for i in range(8):
        t=i*pi/4
        F=frame(t,1.615*sin(t),cy-1.615*cos(t))
        arch(F,0,.42,50.482,52.147,52.581,coal,patina)
    dome(53.055,1.966,1.746)
    sphere('Guldkula',(0,cy,54.961),(.467,.467,.481),brass)
    cross(0,cy,55.37)
    flush()

    start('Oscar Fredriks kyrka')
    zinc='#41494C'
    brick='#97382C'
    teal='#79B1A2'
    trim='#5E3934'
    ochre='#C7A66C'
    red='#933C32'
    dark='#484344'
    def rose(F,x,z,r):
        disk(F,'Rosfönster',ochre,x,-.21,z,r,.21,24)
        disk(F,'Rosglas','#364562',x,-.342,z,r*.9,.14,24)
        for k in range(12):
            t=tau*k/12
            a,b=x+.589*r*cos(t),z+.589*r*sin(t)
            disk(F,'Masverk',ochre,a,-.439,b,r*.153,.067,10)
            disk(F,'Glas','#485974',a,-.494,b,r*.113,.074,10)
            line('Eker',ochre,F(x,-.45,z),F(x+r*.868*cos(t),-.45,z+r*.868*sin(t)),.046,4)
            disk(F,'Glas',('#734943' if k%2==0 else '#495567'),x+r*.791*cos(t),-.438,z+r*.791*sin(t),r*.072,.093,8)
        disk(F,'Mittrosett',ochre,x,-.513,z,r*.286,.114,12)
        disk(F,'Mittglas','#943D47',x,-.592,z,r*.208,.07,12)
    def buttress(F,x,z,t):
        for a,b,w in [(0,z*.29,1.52),(z*.29,z*.78,1.21),(z*.78,z,.92)]:
            rect(F,'Strävpelare',red,x,-.42,(b+a)/2,w,w,b-a)
            rect(F,'Avtäckning',teal,x,-.42,b,w+.19,w+.21,.32)
        for k in range(1,int(z/1.26)):
            width=1.52 if k*1.26<z*.29 else (1.21 if k*1.26<z*.78 else .92)
            rect(F,'Mönstertegel',trim,x,-.42,k*1.26,width+.044,width+.048,.19)
        spire(*F(x,-.42,z),.94,t,teal,4)
    def front(F,w,z,h,big=False):
        for k in range(1,int(h/1.26)):
            v=1.26*k
            width=w if v<z else w*(h-v)/(h-z)
            if width>.32:
                rect(F,'Tegelband',trim,0,-.013,v,2*width,.061,.17)
        arch(F,0,w*.68,2.1,z-2,h*.768,glass,ochre,True,5)
        rose(F,0,h*.54,w*.457)
        rose(F,0,h*.875,w*.135)
        for s in [-1,1]:
            buttress(F,s*(w-.38),z+2,5.25)
            line('Vindskiva',teal,F(s*w,-.213,z),F(0,-.213,h+.34),.141)
        if big:
            panel(F,'Förhall',red,[(-3.47,0),(3.47,0),(3.47,7.23),(0,11.76),(-3.47,7.23)],-1.42,3.21)
            arch(F,0,2.3,.123,5.4,8.35,'#382528',ochre,True,0,-3.11)
            trace('Portal',teal,[F(-3.52,-3.1,7.24),F(0,-3.1,11.92),F(3.52,-3.1,7.24)],.21)
    # longitudinal nave, transept, choir and north-east tower
    gable(A,8.6,22.58,17.92,30.41,brick,dark)
    gable(frame(pi/2,0,7.4),7.42,15.92,18.33,30.96,brick,zinc)
    front(frame(0,0,-22.58),8.6,17.92,30.41,True)
    cross(0,-22.58,30.7)
    for s in [-1,1]:
        gable(frame(0,s*9.72,-11.18),2.88,11.18,10.26,16.76,brick,zinc)
        arch(frame(0,s*9.72,-22.36),0,1.7,2,8.76,11.81,glass,ochre,True,2)
        F=frame(s*pi/2,s*15.92,7.4)
        front(F,7.42,18.33,30.96)
        spire(s*15.92,7.4,30.82,.748,4.03,teal)
        F=frame(s*pi/2,s*12.6,-11.18)
        for i in range(-2,3):
            x=i*4.44
            panel(F,'Sidogavel',brick,[(x-2.22,10),(x+2.22,10),(x,15.66)],-.063,.21)
            trace('Vindskiva',teal,[F(x-2.22,-.28,10),F(x,-.28,15.78),F(x+2.22,-.28,10)],.117)
            arch(F,x,1.43,1.63,9.33,12.76,glass,ochre,True,2,-.234)
        for i in range(6):
            buttress(F,i*4.44-11.1,11.66,3.96)
    line('Kor',brick,(0,24,0),(0,24,19.65),8.4,10)
    spire(0,24,19.58,8.67,12.31,zinc,10)
    cross(0,24,31.89)
    # Patinated ribs on the side aisles and a segmented slate roof
    for side in [-1,1]:
        for k in range(28):
            y0=-22.487+k*.811
            line('Ståndfals','#57615C',(0,y0,30.761),(side*8.789,y0,18.179),.043,4)
        for k in range(4):
            x0=side*(8.775+1.839*k)
            line('Ståndfals','#536259',(x0,7.4,31.29),(x0,.01,18.926),.054,4)
    for j in range(10):
        p=tau*j/10
        x,y=8.457*cos(p),24+8.457*sin(p)
        line('Nockbeslag',teal,(x,y,19.74),(0,24,31.97),.09,4)
    for s in [-1,1]:
        G=frame(s*pi/2,8.6*s,-11.18)
        for k in range(7):
            x=(k-3)*3.131
            panel(G,'Glas',glass,[(x-1.08,14.74),(x+1.08,14.74),(x,16.827)],-.136,.131)
            trace('Glasram',ochre,[G(x-1.08,-.234,14.74),G(x,-.234,16.827),G(x+1.08,-.234,14.74)],.069)
        rect(G,'Kopparlist',teal,0,-.178,17.526,22.26,.396,.207)
    for k in range(5):
        a=(k+.5)*pi/5+pi/2
        F=frame(a,7.99*sin(a),24-7.99*cos(a))
        arch(F,0,1.96,6.12,15.09,18.02,glass,ochre,True,2)
        panel(F,'Tegelgavel',[brick,red][k%2],[(-2.569,19.55),(2.569,19.55),(0,23.863)],.756,1.722)
        trace('Kopparlist',teal,[F(-2.569,-.212,19.55),F(0,-.212,23.863),F(2.569,-.212,19.55)],.155)
        rose(F,0,20.759,.669)
        rose(F,0,14.64,1.011)
        arch(F,0,1.389,1.163,3.66,5.338,glass,ochre,True,2)
        for j in range(1,16):
            rect(F,'Mönstertegel',trim,0,-.011,j*1.26,5.113,.047,.171)
        buttress(F,-2.52,18.88,4.36)
    x,y=-11.63,17.81
    rect(A,'Klocktorn',red,x,y,20.44,9.72,9.72,40.88)
    for k in range(4):
        t=k*pi/2
        F=frame(t,x+4.86*sin(t),y-4.86*cos(t))
        for j in range(1,30):
            rect(F,'Mönstertegel',trim,0,-.032,1.34*j,9.73,.077,.153)
        for j in [-1.57,0,1.57]:
            arch(F,j,.564,22.9,30.14,31.64,coal,ochre,True)
        # On the two exposed faces the base is buttressed, with an arched
        # entrance towards the street and a traceried opening toward the choir.
        if k in [2,3]:
            for side in [-1,1]:
                u=side*3.59
                for a,b,w in [(0,6.1,1.57),(6.1,15.92,1.31),(15.92,21.56,1.06)]:
                    rect(F,'Strävpelare',red,u,-.92,(a+b)*.5,w,2.067,b-a)
                    rect(F,'Kopparplåt',teal,u,-.946,b,w+.137,2.129,.237)
                for j in range(1,16):
                    rect(F,'Mönstertegel',trim,u,-1.976,j*1.34,1.588 if j<5 else 1.323,.092,.183)
                spire(*F(u,-1.122,21.611),.862,3.319,teal,4)
                for j in range(10):
                    u1=j*.324
                    rect(F,'Mönstertegel',ochre,u1*side,-.192,32.698,.148,.306,.612)
            panel(F,'Tegelgavel',red,[(-3.33,0),(3.33,0),(3.33,8.81),(0,14.634),(-3.33,8.81)],-.932,1.948)
            trace('Kopparlist',teal,[F(-3.479,-2.066,8.742),F(0,-2.066,14.849),F(3.479,-2.066,8.742)],.216)
            for j in range(1,10):
                h=1.34*j
                w=3.331 if h<8.81 else 3.331*(14.634-h)/5.824
                rect(F,'Mönstertegel',trim,0,-1.921,h,2*w,.069,.209)
            if k==3:
                arch(F,0,2.405,.293,6.412,10.392,coal,red,True,0,-2.034)
                arch(F,0,2.012,.347,5.91,9.646,'#483128',trim,True,0,-2.139)
                for side in [-1,1]:
                    for j in range(2):
                        rect(F,'Träpanel','#5B3930',side*.944,-2.218,1.648+j*2.311,1.677,.091,1.962)
                    disk(F,'Mässing',brass,side*.275,-2.319,2.441,.127,.148,12)
                for j in range(2):
                    rect(F,'Steg',stone[2],0,-2.493+j*.219,.091+j*.17,4.746-j*.238,.38,.177)
            else:
                arch(F,0,2.31,1.526,6.12,10.304,glass,ochre,True,3,-2.078)
                rose(frame(t,*F(0,-2.012,0)[:2]),0,6.914,1.43)
            rose(frame(t,*F(0,-1.981,0)[:2]),0,11.771,.712)
            disk(F,'Blindering',trim,0,-.091,18.066,2.166,.239,16)
            disk(F,'Blindering',red,0,-.237,18.066,1.824,.121,16)
            for j in range(4):
                a=j*pi/2
                disk(F,'Fyrpass',coal,cos(a)*.673,-.336,18.066+sin(a)*.673,.623,.104,10)
            rect(F,'Gesims',teal,0,-.176,21.662,9.786,.588,.298)
            for j in range(14):
                rect(F,'Kragsten',trim,-3.3+j*.504,-.152,21.218,.268,.368,.581)
        buttress(F,-4.36,33.78,8.69)
        clock(F,36.64,1.76,lime)
        rect(F,'Gesims',ochre,0,-.21,40.22,9.92,.52,.52)
    spire(x,y,40.85,6.95,28.76,zinc)
    # Four miniature gabled louvres and ridgeline hoops
    for k in range(4):
        t=k*pi/2
        F=frame(t,x,y)
        panel(F,'Tornkupa',teal,[(-.86,42.279),(.86,42.279),(0,45.986)],-4.178,1.932)
        arch(F,0,.452,42.543,43.528,44.917,coal,teal,True,0,-5.192)
        for u in [-.549,.549]:
            line('Fial',teal,F(u,-4.99,40.272),F(u,-4.99,42.569),.09,4)
        # Slender corner spires above the belfry
        u,v,_=F(-4.183,-4.183,0)
        spire(u,v,40.703,1.371,11.247,zinc,4)
        line('Tornspira',coal,(u,v,51.871),(u,v,52.987),.041)
        arch(F,0,.619,46.211,47.976,49.306,coal,teal,True,0,-5.112)
        panel(F,'Kopparkupa',zinc,[(-.816,45.011),(.816,45.011),(0,50.611)],-4.056,2.008)
        for j in range(9):
            rect(F,'Kragsten',ochre,j-4,-4.982,39.539,.418,.527,.724)
    for k in range(4):
        t=k*pi/2
        F=frame(t,x,y)
        for j in range(3):
            rect(F,'Tornjalusi',zinc,0,-5.239,42.945+j*.36,.85,.143,.098)
    for z,r in [(61,1.96),(64.732,1.083),(66.81,.61)]:
        line('Spirband',teal,(x,y,z-.083),(x,y,z+.083),r+.173,8)
    G=frame(0,0,-25.61)
    for s in [-1,1]:
        rect(G,'Portblad',trim,s*1.047,-.21,2.524,2,.21,4.805)
        for z in [1.476,3.652]:
            rect(G,'Ekpanel','#633830',s*1.047,-.339,z,1.664,.117,1.723)
        disk(G,'Beslag',brass,s*.266,-.417,2.449,.179,.124,8)
        trace('Portalbåge',ochre,[G(s*2.59,-.34,.4),G(s*2.59,-.34,5.61),G(s*2,-.34,7.344),G(0,-.34,9.094)],.115)
    cross(x,y,69.61)
    flush()

    def sash(F,x,z,w,h,shutters=False):
        rect(F,'Omfattning',trim if shutters else lime,x,-.067,z,w+.22,.19,h+.23)
        rect(F,'Ruta','#344853',x,-.18,z,w,.071,h)
        for i in [-1,0,1]:
            rect(F,'Spröjs',slate,x+w*i/4,-.23,z,.047,.061,h)
        for j in [-2,-1,0,1,2]:
            rect(F,'Tvärstycke',slate,x,-.23,z+h*j/6,w,.063,.041)
        rect(F,'Bleck',teal if shutters else slate,x,-.16,z-h/2,w+.21,.32,.11)
        if shutters:
            for s in [-1,1]:
                rect(F,'Lucka','#78A69B',x+s*w*.73,-.127,z,w*.42,.16,h)
                for k in [-1,1]:
                    rect(F,'Gångjärn',slate,x+s*w*.67,-.23,z+k*h*.34,w*.3,.057,.055)
    start('Kronhuset')
    teal='#8BB1A1'
    trim='#854535'
    lime='#AEA493'
    gable(frame(pi/2),8,24,12,23.74,'#924C3C',teal)
    for s in [-1,1]:
        F=frame(0 if s==1 else pi,0,-s*8)
        panel(F,'Mittgavel','#924C3C',[(-6.19,11.75),(6.19,11.75),(0,23.35)],-.13,.46)
        panel(F,'Takplåt',teal,[(-6.22,11.803),(0,23.35),(6.22,11.803),(6.22,12.041),(0,23.561),(-6.22,12.041)],3.81,8.51)
        line('Hängränna',lime,F(-24,-.317,11.837),F(24,-.317,11.837),.117,6)
        for x in [-23.426,-6.127,6.127,23.426]:
            line('Stuprör',zinc,F(x,-.464,.184),F(x,-.464,11.849),.079)
        for x in [-2.734,2.734]:
            sash(frame(0 if s==1 else pi,0,-s*8.46),x,13.492,1.117,1.787)
        for u in [-1.592,1.592]:
            rect(F,'Portsten',stone[3],u,-.194,1.873,.369,.482,3.694)
        disk(F,'Vapensköld',lime,0,-.157,5.786,.639,.216,8)
        disk(F,'Brons',brass,0,-.302,5.786,.353,.145,8)
        for j in range(-4,5):
            for z in [3.23,8.52]:
                if j==0 and z<4:
                    arch(F,0,1.36,.1,3.38,4.69,'#3A2924',stone[1])
                else:sash(F,j*5.25,z,1.72,2.17,True)
        for j in range(-4,6):
            rect(F,'Strävpelare',trim,(j-.5)*5.25,-.22,5.98,.58,.89,11.96)
            rect(F,'Krön',teal,(j-.5)*5.25,-.22,11.97,.74,.98,.17)
        # Sheet-metal dormers on the side slopes
        for x in [-15,15]:
            for y,z in [(1.359,14.468),(4.451,18.899)]:
                panel(F,'Takkupa',teal,[(x-.911,z),(x+.911,z),(x+.911,z+1.54),(x,z+2.118),(x-.911,z+1.54)],y+.833,1.826)
                rect(F,'Kupolglas',glass,x,y-.123,z+.929,.947,.141,1.078)
                rect(F,'Fönsterpost',white,x,y-.214,z+.929,.09,.078,1.078)
                trace('Kupans tak',zinc,[F(x-.998,y-.182,z+1.527),F(x,y-.182,z+2.183),F(x+.998,y-.182,z+1.527)],.102,4)
        for j in range(-4,5):
            x=j*5.25
            for z in [3.23,8.52]:
                trace('Tegelvalv',trim,[F(x+cos(t*pi/8),-.122,z+1.283+.42*sin(t*pi/8)) for t in range(9)],.083,4)
        for i in range(-34,35):
            line('Plåtfals','#61897D',F(i*.7,-.24,12.19),F(i*.7,8,24.118),.036,4)
        for F in [frame(0 if s==1 else pi,0,-s*8.46),frame(s*pi/2,s*24,0)]:
            for z in [13.52,16.28,19.07,21.358]:
                sash(F,0,z,1.18,1.78)
        for x in [-4.84,0,4.84]:
            for z in [3.23,8.52]:sash(F,x,z,1.72,2.17,True)
    flush()
    start('Kronhusbodarna – gårdslänga')
    lime='#C8BCA2'
    gable(frame(pi/2),4.61,16.8,5.33,9.42,'#E4C885','#983F28')
    for s in [-1,1]:
        F=frame(0 if s==1 else pi,0,-s*4.61)
        for x in [-14,-10.5,-7,-3.5,3.5,7,10.5,14]:
            if (s==1 and x in [7,10.5]):
                sash(F,x,3.036,1.024,1.612)
            elif s==-1 and x in [7,-7]:
                arch(F,x,1.268,.091,3.477,3.812,'#696D71',lime)
                rect(F,'Portlist',coal,x,-.171,1.824,.064,.11,3.473)
                for k in [-1,1]:
                    rect(F,'Överljus',glass,x+k*.612,-.167,3.172,1.049,.127,.53)
            else:
                sash(F,x,2.48,1.988 if abs(x)==3.5 else 1.78,2.33)
        for x in [-15.992,15.992]:
            line('Stuprör',zinc,F(x,-.227,.146),F(x,-.227,5.392),.089,6)
        rect(F,'Takränna',zinc,0,-.245,5.295,34.34,.154,.201)
        for k in range(-55,56):
            line('Tegelpanna','#AB5033',F(k*.304,-.239,5.498),F(k*.304,4.61,9.769),.057,4)
        arch(F,0,1.16,.11,3.17,3.61,'#335447',lime)
        for x in [-.5,.5]:sash(F,x,2.36,.75,1.12)
        for i in range(16):
            p=i/16
            line('Tegelpanna','#B86241',F(-17,-.23+4.84*p,5.5+4.25*p),F(17,-.23+4.84*p,5.5+4.25*p),.071)
        rect(F,'Skorsten',stone[2],9,4.29,9.58,1.21,1.04,2.06)
        rect(F,'Skorstenskrön',slate,9,4.29,10.67,1.4,1.23,.23)
        G=frame(s*pi/2,s*16.8,0)
        sash(G,0,6.6,1.19,1.56)
        for x in [-1.92,1.92]:sash(G,x,2.48,1.78,2.33)
    for s in [-1,1]:
        F=frame(0 if s==1 else pi,0,-s*4.61)
        for x in [4.23,9.42]:
            y=1.89
            z=7.281
            for u in [-.682,.682]:
                line('Takluckans ram',coal,F(x+u,y-.478,z-.268),F(x+u,y+.478,z+.568),.092)
            for j in range(8):
                dy=j*.127-.444
                rect(F,'Taklucka',slate,x,y+dy,z+.151+dy*.878,1.29,.166,.183)
        for x in [-14,-3.5,3.5,14]:
            trace('Putsomfattning',white,[F(x+cos(t*pi/8),-.144,3.683+.27*sin(t*pi/8)) for t in range(9)],.082,4)
        for x in [-1.527,1.527]:
            trace('Konsol',coal,[F(x,-.116,2.84),F(x,-.613,3.471),F(x,-.613,3.271)],.041)
            rect(F,'Lyktglas','#F4D59E',x,-.613,3.094,.263,.236,.387)
            for z in [2.892,3.298]:
                rect(F,'Lyktplåt',coal,x,-.613,z,.366,.334,.084)
    flush()

heritage()

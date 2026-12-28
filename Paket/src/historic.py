# Procedural exteriors. Local X runs along a facade, local -Y points out.
def historic_landmarks():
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
        line('Spira','#83837E',F(x,y,z-.1),F(x,y,z+1.04),.04)
        line('Spirfot',c,F(x,y,z-.08),F(x,y,z+.2),.069,8)
        sphere('Kula',F(x,y,z+.27),(.106,.106,.112),c)

    start('Skansen Kronan')
    mortar='#B5ADA1'
    stone=['#4E4745','#5C534C','#493E3C','#706359','#654E43','#514F50','#7B665B','#3E3D41']
    slate='#677178'
    coal='#282B30'
    gold='#F2BE54'
    brass='#BD8030'
    copper='#458078'
    # Fragment the facade into clipped Voronoi cells. Each cell has a shallow
    # shoulder and a broad face, leaving a visible bed of lime mortar.
    from mathutils.geometry import tessellate_polygon
    def exterior_of_hole(shape,hole):
        # A supporting line of the convex arch trims only stones near the reveal.
        # Small shards hidden by the arch moulding can be omitted.
        if len(shape)<3:return []
        cx=sum(p[0] for p in shape)/len(shape)
        cy=sum(p[1] for p in shape)/len(shape)
        if abs(cx-hole[0][0])>3.9 or abs(cy-hole[0][1])>4.5:return shape
        best=None
        for (u,v),(x,y) in zip(hole,hole[1:]+hole[:1]):
            nx,ny=y-v,u-x
            scale=hypot(nx,ny)
            nx/=scale;ny/=scale
            a=nx*u+ny*v
            gap=nx*cx+ny*cy-a
            if best is None or gap>best[0]:best=(gap,nx,ny,a)
        _,nx,ny,a=best
        out=[]
        for (u,v),(x,y) in zip(shape,shape[1:]+shape[:1]):
            d=nx*u+ny*v-a
            e=nx*x+ny*y-a
            if d>=0:out.append((u,v))
            if d*e<0:
                t=d/(d-e)
                out.append((u+(x-u)*t,v+(y-v)*t))
        return out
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
            for hole in holes:
                shape=exterior_of_hole(shape,hole)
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

    def octagon(a,b,z):
        return [(-b,-a,z),(b,-a,z),(a,-b,z),(a,b,z),(b,a,z),(-b,a,z),(-a,b,z),(-a,-b,z)]
    def octlayer(name,c,a,b,z,A,B,Z):
        shell(name,c,octagon(A,B,Z),octagon(a,b,z))
    octlayer('Murkärna',stone[2],10.31,5.67,0,10.31,5.67,14.4)
    octlayer('Sockel',stone[2],12.16,6.68,0,12.046,6.624,.126)
    octlayer('List',stone[3],12.13,6.65,13.3,12.14,6.65,13.5)
    octlayer('Takfot',coal,12.25,6.7,14.2,12.58,6.84,14.65)
    octlayer('Blytak',slate,12.7,6.92,14.65,1.05,.57,22.02)
    octlayer('Droppkant','#919594',12.71,6.93,14.58,12.71,6.93,14.73)
    perimeter=octagon(12,6.6,0)
    eaves=octagon(12.7,6.92,14.65)
    for i,(p,q) in enumerate(zip(perimeter,perimeter[1:]+perimeter[:1])):
        x,y,_=p
        X,Y,_=q
        width=hypot(X-x,Y-y)
        F=frame(atan2(Y-y,X-x),(x+X)/2,(y+Y)/2)
        holes=[]
        def arc(x,z,w,h,n=12):
            return [(x-w,z),(x+w,z)]+[(x+w*cos(j*pi/n),z+h+w*sin(j*pi/n)) for j in range(n+1)]
        def reveal(x,z,w,h,door=False,shutter=False,glass=True):
            outer=arc(x,z,w,h)
            holes.append(outer)
            if shutter:
                deep=.144
                inner=arc(x,z+.032,w-.037,h-.027)
            elif door:
                deep=1.417
                inner=arc(x,z+.086,w-.096,h-.023)
            else:
                deep=1.079
                inner=arc(x,z+.084,w*.567,h*.694)
            for k in range(len(outer)):
                a,b=outer[k-1],outer[k]
                c,d=inner[k],inner[k-1]
                add('Smygsten',stone[(k+3)%len(stone)] if not door else '#CFBFA6',
                    [F(a[0],0,a[1]),F(b[0],0,b[1]),F(c[0],deep,c[1]),F(d[0],deep,d[1])],[(0,1,2,3)])
            if door:
                panel(F,'Valv',coal,inner,deep+.044,.103)
                for k in range(5):
                    rect(F,'Trappsten',stone[3],x,.248+k*.251,z+.072+.134*k,w*1.773,.269,.148)
            elif shutter:
                panel(F,'Trälucka','#964837',inner,.186,.111)
                for k in range(-5,6):
                    u=k*w/6
                    H=h+sqrt(max(.001,(w-.044)**2-u*u))-.089
                    rect(F,'Träfog','#663628',x+u,.116,z+.052+H/2,.017,.041,H)
                if glass:
                    rect(F,'Fönsterkarm',coal,x,.078,z+.966,1.083,.112,1.096)
                    rect(F,'Fönsterglas','#657582',x,.014,z+.966,.923,.053,.961)
                    for k in [-1,0,1]:
                        rect(F,'Spröjs',coal,x+k*.238,-.038,z+.966,.037,.052,.966)
                        rect(F,'Spröjs',coal,x,-.038,z+.966+k*.228,.956,.052,.032)
            else:
                panel(F,'Kanonport',coal,inner,deep+.012,.063)
                rect(F,'Fönsterglas','#647487',x,deep-.065,z+.535,.925,.055,.835)
                for k in [-1,0,1]:
                    rect(F,'Spröjs',coal,x+k*.236,deep-.12,z+.535,.036,.048,.848)
                    rect(F,'Spröjs',coal,x,deep-.12,z+.535+k*.214,.931,.043,.039)
            for k in range(15):
                a=k*pi/15+.012
                b=(k+1)*pi/15-.012
                r=w+rand.uniform(.3,.464)
                panel(F,'Valvsten',rand.choice(stone),[(x+rad*cos(t),z+h+rad*sin(t)) for rad,t in [(w,a),(r,a),(r,b),(w,b)]],-.062,.182)
            rect(F,'Solbänk',stone[3],x,-.047,z,2*w+.2,.225,.087)
        for level,zp in enumerate([5.04,10.05]):
            for dx in ([-3.72,0,3.72] if i%2==0 else [0]):
                shut=i==4 and (level==0 or dx>0)
                reveal(dx,zp,.962,1.108,shutter=shut,glass=dx<0)
        if i==0:
            reveal(3.69,.147,.791,1.783,door=True)
            panel(F,'Öppet portblad',coal,arc(5.28,.153,.773,1.772),-.209,.148)
            for h in [.476,1.94]:
                rect(F,'Järnbeslag','#181B21',5.061,-.315,h,1.11,.104,.115)
            rect(F,'Namntavla',coal,3.69,-.177,3.643,1.836,.179,.641)
            for h in [3.369,3.907]:
                rect(F,'Mässing',brass,3.69,-.291,h,1.724,.061,.043)
            disk(F,'Mässingssigill',gold,3.69,-.291,3.643,.173,.082,8)
        if i==4:
            panel(F,'Källarport','#564138',arc(3.67,.119,.712,1.29),-.186,.146)
            for z in [.406,1.374]:
                rect(F,'Järnband',coal,3.67,-.29,z,1.296,.087,.129)
        # Triangulate the outer mortar skin around the genuinely recessed ports.
        loops=[[(-width/2,.025),(width/2,.025),(width/2,14.346),(-width/2,14.346)]]+[h[::-1] for h in holes]
        planar=[q for loop in loops for q in loop]
        triangles=[]
        for a,b,c in tessellate_polygon([[Vector(q) for q in loop] for loop in loops]):
            x1,y1=planar[a];x2,y2=planar[b];x3,y3=planar[c]
            area=(x2-x1)*(y3-y1)-(x3-x1)*(y2-y1)
            if abs(area)>1e-8:triangles.append((a,b,c) if area>0 else (c,b,a))
        add('Murbruk',mortar,[F(u,0,v) for u,v in planar],triangles)
        rubble(F,width,.121,14.125,.619)
        for j in range(9 if i%2==0 else 5):
            pos=(j-4)*1.46 if i%2==0 else (j-2)*1.46
            rect(F,'Takstöd',stone[2],pos,-.16,14.04,.44,.74,.72)
            rect(F,'Kapitäl',stone[3],pos,-.25,14.28,.6,.81,.19)
            if j in ([0,1,2,4,5,7] if i%2==0 else ([0,2] if i==7 else [0,1,3])):
                rect(F,'Skottglugg',coal,pos+.73,-.14,13.93,.55,.09,.43)
        if i==4:
            # Spiral fire stair, intermediate landing and return to the upper ports.
            stair='#272A30'
            def step(t,r,z):
                return F(-1.718+r*cos(t),-1.304+r*sin(t),z)
            line('Stålstolpe',stair,F(-1.718,-1.304,0),F(-1.718,-1.304,11.081),.103,9)
            turns=3.0
            count=54
            rail=[]
            for j in range(count):
                t=turns*tau*j/count
                angle=t+turns*tau/count
                z=10.05*(j+1)/count
                profile=[(t,.078),(t,.986),(angle,.986),(angle,.078)]
                shell('Trappsteg',stair,*[[step(u,r,H) for u,r in profile] for H in [z,z-.068]])
                if j%2==0 or not globals().get('low',False):
                    line('Räckesståndare',stair,step(t,.976,z),step(t,.976,z+.978),.026,4)
                rail.append(step(t,.983,z+.961))
            trace('Ledstång',stair,rail,.041,5)
            for z,left,right in [(5.04,-2.337,.831),(10.05,-4.448,-.738)]:
                rect(F,'Avsats',stair,(left+right)/2,-.704,z-.079,right-left,1.376,.151)
                line('Ledstång',stair,F(left,-1.373,z+.942),F(right,-1.373,z+.942),.041)
                for j in range(8):
                    u=left+(right-left)*j/7
                    line('Räcke',stair,F(u,-1.373,z),F(u,-1.373,z+.942),.033,4)
                for u in [left+.216,right-.216]:
                    line('Konsol',stair,F(u,-.171,z-.916),F(u,-1.267,z-.116),.07,4)
        a,b=Vector(eaves[i]),Vector(eaves[(i+1)%8])
        for j in range(round(width/.66)):
            u=a.lerp(b,j/round(width/.66))
            line('Ståndfals','#818A8D',u,(u.x*.082,u.y*.082,22.05),.036)
    lathe('Lanternin',copper,[(1.18,21.94),(.92,22.36),(.92,23.98),(1.2,24.38),(.98,24.74)],12)
    for z in [22.42,23.04,24.19]:
        lathe('Kopparband','#325650',[(1.08,z),(1.08,z+.13)],12)
    for k in range(8):
        G=frame(k*pi/4)
        rect(G,'Lanterninlucka','#21423F',0,-.92,23.56,.36,.076,.78)
        trace('Kopparsvep','#66998B',[G(.34,-.823,22.37),G(.34,-.94,23.32),G(.39,-1.15,24.34)],.058)
    for k in range(8):
        G=frame(k*pi/4)
        trace('Kopparvolut','#668E7D',[G(0,-.974,23.281),G(0,-1.277,23.639),G(0,-1.35,24.158),G(0,-1.233,24.403),G(0,-.984,24.141)],.146,6)
    for j in range(16):
        G=frame(j*pi/8)
        trace('Lilja',gold,[G(-.18,-1.21,25.24),G(0,-1.34,25.59),G(.18,-1.21,25.24)],.048)
    lathe('Kronring',gold,[(1.02,24.71),(1.22,24.86),(1.27,25.22),(1.36,25.32)])
    lathe('Kronfot',brass,[(1.11,24.56),(1.53,24.799)],20)
    for i in range(8):
        F=frame(i*pi/4)
        points=[F(x,0,z) for x,z in [(1.2,25.12),(1.676,25.34),(1.878,25.74),(1.696,26.18),(1.388,26.294),(.85,26.395),(.27,26.303),(0,26.376)]]
        trace('Kronbåge',gold,points,.115,8)
        sphere('Guldpärla',points[3],(.165,.165,.165),'#FFE6A5')
        for a,b in zip(points[1:5],points[2:6]):
            u=Vector(a).lerp(Vector(b),.48)
            line('Guldkula',gold,u,u+Vector((0,0,.139)),.145,8)
        sphere('Juvel',F(1.25,0,25.02),(.11,.15,.13),brass)
    sphere('Riksäpple',(0,0,26.69),(.335,.335,.325),gold)
    line('Kors',gold,(0,0,26.94),(0,0,27.92),.09,8)
    line('Kors',gold,(-.34,0,27.55),(.34,0,27.55),.09,8)
    flush()

    start('Feskekôrka')
    brick='#C7AF87'
    brick2='#AE8E63'
    stonebase='#938579'
    metal='#C2C5C6'
    edge='#919697'
    burgundy='#4E3226'
    reflection='#849294'
    def gothic(F,w,b,z,tip,door):
        def height(x):
            return z+(tip-z)*sqrt(max(0,(1-abs(x)/w)*(1+abs(x)/(2*w))))
        points=[(x,height(x)) for x in [w,w*.968,w*.875,w*.72,w*.5,w*.25,0,-w*.25,-w*.5,-w*.72,-w*.875,-w*.968,-w]]
        panel(F,'Spetsbåge glas',reflection,[(-w,b),(w,b)]+points,-.076,.12)
        trace('Valv',burgundy,[F(x,-.15,h) for x,h in [(w,b)]+points+[(-w,b)]],.066,5)
        for k in range(-4,5):
            x=k*w/5
            h=height(x)
            m=.103 if abs(k)==2 else .033
            rect(F,'Fönsterpost',burgundy,x,-.16,(b+h)/2,m,.086,h-b)
        for a in range(1,6):
            h=b+(tip-b)*a/6
            dx=w if h<=z else w*(sqrt(9-8*((h-z)/(tip-z))**2)-1)/2
            rect(F,'Spröjs',burgundy,0,-.17,h,2*dx,.044,.119 if a==2 else .036)
        for side in [-1,1]:
            # Shallow, radiating brick courses follow the Gothic arch.
            for j in range(12):
                a=j*pi/24
                t=(j+.927)*pi/24
                poly=[]
                for theta,r in [(a,.064),(a,.204),(t,.204),(t,.064)]:
                    u=w*cos(theta)
                    poly.append((side*(u+r*cos(theta)),height(u)+r*sin(theta)))
                panel(F,'Valvtegel',brick2 if j%3==1 else '#BEA077',poly if side>0 else poly[::-1],-.093,.127)
        rect(F,'Fönsterbleck',burgundy,0,-.147,b,2*w+.2,.32,.13)
        if door:
            rect(F,'Entré',burgundy,0,-.08,b/2,2*w,.22,b)
            for s in [-1,1]:
                for a in [.25,.75]:
                    rect(F,'Dörrglas','#324650',s*w*a,-.208,b*.567,w*.5-.12,.051,b*.73)
                rect(F,'Handtag','#CEAB6D',s*.115,-.28,1.14,.043,.115,.59)
                rect(F,'Dörrlist',burgundy,s*w*.5,-.25,1.1,w,.05,.077)
        else:
            rect(F,'Tegelsockel','#AC946C',0,-.009,.489,5.81,.071,.382)
    def rooftrim(F,w,z,h):
        for s in [-1,1]:
            for delta,r,c in [(0,.209,metal),(-.335,.054,brick2),(-.493,.051,brick2)]:
                trace('Vindskiva',c,[F(s*w,-.171,z+delta),F(0,-.171,h+delta)],r,6)
        finial(F,0,-.086,h,metal)
    # Main pitched roof and seven intersecting cross gables on each side.
    L=21
    H=13.08
    e=3.33
    B=7.6
    end=frame(pi/2)
    panel(end,'Tegelgavel',brick,[(-B,0),(B,0),(B,e),(0,H),(-B,e)],0,L*2)
    rect(W,'Grund',stonebase,0,0,.172,L*2+.21,B*2+.563,.344)
    panel(end,'Plåttak',metal,[(-B-.19,e-.14),(0,H+.05),(B+.19,e-.14),(B+.19,e+.068),(0,H+.258),(-B-.19,e+.068)],0,L*2+.27)
    for sign in [-1,1]:
        F=frame(0 if sign==1 else pi)
        for j in range(-27,28):
            x=j*.75
            line('Takfals',edge,F(x,0,H+.26),F(x,-B-.19,e+.067),.022,4)
        # Alternating sheet courses between the upright folds.
        for j in range(9):
            u=(j+.75)/9
            y=-(B+.19)*u
            z=H+.258+u*(e+.068-H-.258)
            for i in range(-14,14):
                x=i*1.5
                line('Tvärfals',edge,F(x,y,z),F(x+.75,y,z),.015,4)
                line('Tvärfals',edge,F(x+.75,y-.357,z-.456),F(x+1.5,y-.357,z-.456),.015,4)
        for i in range(-3,4):
            X=i*6
            G=frame(0 if sign==1 else pi,*F(X,-B-.21,0)[:2])
            panel(G,'Frontespis tegel',brick,[(-3,0),(3,0),(3,e),(0,9),(-3,e)],2.55,5.1)
            panel(G,'Takplåt',metal,[(-2.992,e),(0,9),(2.992,e),(2.992,e+.24),(0,9.24),(-2.992,e+.24)],2.43,5.15)
            rooftrim(G,3,e+.097,9.1)
            # Canal frontage (local -Y): a tripartite door flanked by
            # paired glazed bays with timber aprons, unlike the street side.
            glazed=sign==1 and abs(i)<=1
            base_z=2.541 if glazed else 1.218
            gothic(G,1.851,base_z,2.673 if not glazed else 2.758,5.896,False)
            if glazed:
                rect(G,'Träomfattning',burgundy,0,-.108,base_z/2,3.713,.238,base_z)
                count=3 if i==0 else 2
                for j in range(count):
                    u=(j+.5-count/2)*3.654/count
                    w=3.654/count-.139
                    h=.452 if count==3 else .89
                    for side in (-1,1):
                        rect(G,'Dörrfoder',burgundy,u+side*w/2,-.282,(2.353+h)*.5,.057,.086,2.38-h)
                    rect(G,'Dörrglas' if i==0 else 'Fönsterglas','#364541',u,-.239,(2.353+h)*.5,w,.081,2.353-h)
                    for k in range(1,4):
                        rect(G,'Spröjs',burgundy,u,-.291,h+k*(2.353-h)/4,w,.048,.036)
                    for k in range(1,count+1):
                        rect(G,'Spröjs',burgundy,u-w/2+w*k/(count+1),-.297,(2.353+h)*.5,.034,.037,2.353-h)
                    if count==2:
                        for k in range(5):
                            rect(G,'Panelbräda','#604435',u,-.266,.128+k*.147,w,.097,.118)
                    else:
                        rect(G,'Handtag','#967B4F',u+w*.38,-.351,1.21,.041,.088,.421)
            if sign==-1:
                if i in [-2,2]:
                    rect(G,'Serviceport',burgundy,0,-.207,1.35,1.79,.188,2.694)
                    rect(G,'Dörrglas','#425153',0,-.314,1.857,1.521,.045,1.426)
                    rect(G,'Handtag',brass,.597,-.37,1.093,.055,.076,.368)
                if i%2:
                    trace('Lyktarm',coal,[G(0,.026,7.355),G(0,-.941,7.94),G(0,-1.473,7.94),G(0,-1.473,7.71)],.034)
                    line('Järnstag',coal,G(0,.026,7.94),G(0,-.956,7.94),.038)
                    line('Lyktglas','#DFCFAC',G(0,-1.473,7.473),G(0,-1.473,7.657),.124,8)
                    line('Mässingsskärm','#877051',G(0,-1.473,7.435),G(0,-1.473,7.51),.235,10)
            for k in range(10):
                a=k*pi/5
                disk(G,'Klinker',brick2,.441*cos(a),-.069,6.912+.441*sin(a),.068,.078,5)
            disk(G,'Tegelram',brick2,0,-.05,6.912,.39,.11)
            disk(G,'Karm',burgundy,0,-.123,6.912,.312,.064)
            disk(G,'Rundfönster',reflection,0,-.166,6.912,.26,.055)
            for d in (-1,1):
                line('Korsspröjs',burgundy,G(-.182,-.212,6.912-d*.182),G(.182,-.212,6.912+d*.182),.022,4)
            # Murade fönsterbröstningar och putsad avtäckning mot kanalen.
            if sign==1 and not glazed:
                rect(G,'Avtäckning',stonebase,0,-.12,1.092,4.132,.326,.124)
                for u in (-1.56,0,1.56):
                    rect(G,'Bröstning',brick2,u,-.091,.683,.163,.194,.681)
                if not low:
                    for j in range(16):
                        rect(G,'Solbänk',brick if j%3 else brick2,(j-7.5)*.242,-.118,.959,.226,.194,.137)
            for j in [-2,-1,1,2]:
                line('Takfals',edge,G(j,-.1,9.24-abs(j)*1.89),G(j,4,9.24-abs(j)*1.89),.02,4)
        for i in range(-3,5):
            X=i*6-3
            rect(F,'Strävpelare',brick2,X,-B-.25,e*.5,.205,.28,e)
            line('Stuprör',metal if sign==1 else burgundy,F(X,-B-.455,.17),F(X,-B-.455,e+.14),.074,7)
            panel(F,'Vattkupa',metal,[(X-.087,e-.32),(X+.087,e-.32),(X+.284,e+.106),(X-.284,e+.106)],-B-.451,.231)
            if sign==-1:
                for z in [.45,1.91,2.936]:
                    line('Rörband',slate,F(X,-B-.455,z-.039),F(X,-B-.455,z+.039),.091,8)
        G=frame(sign*pi/2,sign*L,0)
        for u in [-4.8,4.8]:
            rect(G,'Tegelband',brick2,u,-.042,e+.09,5.36,.138,.303)
        gothic(G,2.174,2.33,4.37,7.527,True)
        rooftrim(G,B+.15,e+.03,H+.14)
        for x in [-4.06,4.06]:
            rect(G,'Ankarjärn',burgundy,x,-.093,3.591,.131,.163,.935)
            for s in [-1,1]:
                line('Kryssankare',burgundy,G(x-.28,-.182,3.591+s*.23),G(x+.28,-.182,3.591-s*.23),.045)
            trace('Lyktarm',coal,[G(x,-.247,3.642),G(x,-.89,3.293),G(x,-.89,4.063)],.057)
            rect(G,'Lyktglas','#D5C8A8',x,-.89,4.245,.424,.448,.541)
            for s in [-1,1]:
                rect(G,'Järnram',coal,x+s*.211,-1.116,4.245,.047,.061,.551)
            for h in [3.961,4.559]:
                rect(G,'Lykthatt',coal,x,-.89,h,.558,.569,.072)
            panel(G,'Lyktkåpa',coal,[(x-.309,4.562),(x+.309,4.562),(x,4.891)],-.89,.583)
        if sign==-1:
            rect(G,'Trädörr','#654F43',-5.967,-.153,1.109,1.111,.233,2.218)
            rect(G,'Dörrlist',burgundy,-5.967,-.209,2.264,1.391,.304,.107)
            for j in range(-2,3):
                rect(G,'Trälist','#735A46',-5.967+.193*j,-.29,1.136,.045,.053,2.163)
        disk(G,'Tegelram',brick2,0,-.055,8.48,.53,.12)
        disk(G,'Karm',burgundy,0,-.132,8.48,.45,.057)
        disk(G,'Rundfönster',reflection,0,-.18,8.48,.38,.053)
        panel(G,'Gavelplåt',edge,[(-2.87,9.27),(2.87,9.27),(0,12.96)],-.047,.1)
        for row in range(8):
            z=9.27+.438*row
            for j in range(-7+row,8-row,2):
                x=j*.362
                panel(G,'Rombplåt',metal,[(x-.352,z),(x,z-.43),(x+.352,z),(x,z+.43)],-.107,.035)
    # Höj nocken över tvärgavlarna med bibehållen lutning för de sju lägre valven.
    flush()
    vertices=assets['Feskekôrka'][1][0]
    for i,(x,y,z) in enumerate(vertices):
        if z>9.35:
            vertices[i]=(x,y,z+(z-9.35)*.28)
    start('Palmhuset')
    ivory='#F3EEE1'
    shade='#C7CCC1'
    pane='#505957'
    sky='#788282'
    def conservatory(x,ang,w,d,z,r,bays,depth_bays,entry,main):
        F=frame(ang,x,0)
        rect(F,'Stensockel','#ABA496',0,0,.165,2*w+.2,2*d+.18,.33)
        rect(F,'Bröstning',shade,0,0,.61,2*w+.15,2*d+.13,.59)
        rect(F,'Glasfasad',pane,0,0,z/2,2*w,2*d,z)
        def arc(i,t=0):
            a=pi*i/16
            return (w+t)*cos(a),z+(r+t)*sin(a)
        panel(F,'Glastak',sky,[arc(i) for i in range(17)],0,2*d)
        for k in range(depth_bays+1):
            y=(k*2/depth_bays-1)*d
            major=k%4==0
            trace('Takbåge',ivory if major else shade,[F(a,y,h) for a,h in [arc(i,.022) for i in range(17)]],.074 if major else .028,4)
        for j in range(1,16):
            u,v=arc(j,.017)
            line('Takås',shade,F(u,-d,v),F(u,d,v),.04,4)
        b=w*.263
        peak=z+r
        panel(F,'Lanternin',pane,[(-b,peak-.27),(b,peak-.27),(b,peak+.51),(0,peak+.91),(-b,peak+.51)],0,2*d+.036)
        panel(F,'Lanternintak',sky,[(-b,peak+.51),(0,peak+.91),(b,peak+.51),(b,peak+.59),(0,peak+.99),(-b,peak+.59)],0,2*d+.09)
        rect(F,'Nock',ivory,0,0,peak+.98,.105,2*d+.2,.115)
        for s in [-1,1]:
            for h in [peak-.09,peak+.5]:
                rect(F,'Taklist',ivory,s*b,0,h,.1,2*d+.14,.105)
            for k in range(0,depth_bays+1,2):
                y=(2*k/depth_bays-1)*d
                trace('Lanterninspröjs',ivory,[F(s*b,y,peak-.11),F(s*b,y,peak+.58),F(0,y,peak+.99)],.042,4)
            G=frame(ang if s==1 else ang+pi,*F(0,-d*s,0)[:2])
            trace('Gavelbåge',ivory,[G(a,-.08,h) for a,h in [arc(i) for i in range(17)]],.146 if main else .086,6)
            trace('Gavelkrön',ivory,[G(a,-.075,peak+h) for a,h in [(-b,-.07),(-b,.56),(0,.987),(b,.56),(b,-.07)]],.08)
            rect(G,'Mittpost',ivory,0,-.074,peak+.47,.108,.122,1.04)
            rect(G,'Tvärpost',ivory,0,-.076,peak+.34,2*b,.11,.08)
            # Diverse panes keep the apparent reflections of foliage low and sky high.
            for k in range(bays):
                u=(2*(k+.5)/bays-1)*w
                r0=z+r*sqrt(max(0,1-(u/w)**2))
                tint=rand.choice(['#485748','#455346','#36453D','#40564F','#56625B'])
                rect(G,'Växtglas',tint,u,-.018,(z+.94)/2,2*w/bays-.014,.045,z-.94)
                if main:
                    rect(G,'Spegling','#67777A',u,-.047,6.286,2*w/bays-.042,.023,2.913)
                if k%4==0:
                    rect(G,'Spegelpanel',ivory,u,-.106,.546,w/bays*1.56,.061,.356)
            for k in range(bays+1):
                u=(2*k/bays-1)*w
                height=z+r*sqrt(max(0,1-(u/w)**2))
                major=k%5==0
                rect(G,'Gavelpost',ivory if major else shade,u,-.065,(height+.69)/2,.155 if major else .049,.145 if major else .084,height-.69)
            for h in ([.87,2.1,3.35,4.7,6.1,z] if main else [.87,2.18,z]):
                rect(G,'Fasadlist',ivory,0,-.074,h,2*w+.17,.171,.187 if h in [.87,4.7,z] else .057)
            for fraction in [.25,.5,.75]:
                rect(G,'Spröjs',ivory,0,-.064,z+r*fraction,2*w*sqrt(1-fraction**2),.095,.108 if fraction==.5 else .047)
            side=frame(ang+s*pi/2,*F(s*w,0,0)[:2])
            for k in range(depth_bays):
                u=(2*(k+.5)/depth_bays-1)*d
                tint=rand.choice(['#45564A','#34453B','#34473A','#57655A','#566659'])
                rect(side,'Växtglas',tint,u,-.011,(z+.87)/2,2*d/depth_bays-.018,.04,z-.87)
            for k in range(0,depth_bays,4):
                u=(2*(k+2)/depth_bays-1)*d
                rect(side,'Gjutjärnsram',ivory,u,-.083,.535,8*d/depth_bays-.12,.091,.55)
                rect(side,'Spegelpanel',shade,u,-.143,.544,8*d/depth_bays-.28,.067,.381)
            for k in range(depth_bays+1):
                u=(2*k/depth_bays-1)*d
                major=k%4==0
                rect(side,'Järnpelare',ivory if major else shade,u,-.056,z/2,.137 if major else .051,.136,z)
                if major:
                    rect(side,'Pelarfot',ivory,u,-.08,.57,.236,.21,1.02)
            for h in ([.89,2.23,3.57,4.8,6.14,z] if main else [.89,2.26,z]):
                rect(side,'Långsida',ivory,0,-.083,h,2*d+.14,.148,.165 if h in [.89,z] else .054)
            if main:
                # Side ribbons of slender window bars and a line of cast braces
                for k in range(0,depth_bays+1,4):
                    u=(2*k/depth_bays-1)*d
                    for t in [-1,1]:
                        line('Gjutjärnsstag',ivory,side(u,-.19,3.384),side(u+t*.361,-.19,3.912),.048,4)
                    rect(side,'Järnsockel',ivory,u,-.14,.541,.334,.222,.929)
                rect(side,'Bärbalk',ivory,0,-.171,3.931,2*d+.141,.247,.189)
                rect(side,'Gjutjärnslist',ivory,0,-.172,4.709,2*d+.12,.244,.146)
                if s==-1:
                    # Rear poles pick up the original high glass arch.
                    for x1 in [-4.042,4.042]:
                        rect(G,'Gjutjärnspelare',ivory,x1,-.148,6.407,.205,.211,11.247)
            if main:
                finial(G,0,-.075,peak+.98,ivory)
                trace('Mittbåge',ivory,[G(b*cos(i*pi/12),-.15,peak-b+b*sin(i*pi/12)) for i in range(13)],.09)
                for k in [-1,1]:
                    rect(G,'Mittstolpe',ivory,b*k,-.106,(z+peak)/2,.17,.185,peak-z)
                    line('Spets',ivory,G(w*k*.62,0,z+r*.77),G(w*k*.62,0,z+r*.77+.83),.06)
            if main:
                for k in [-1,1]:
                    # Arcaded cast-iron tracery and finials on the transverse portal
                    for j in range(6):
                        a=j*pi/12
                        x1=k*(b+.574)
                        x2=k*(b+.185)
                        line('Solfjäderspröjs',ivory,G(x1,-.169,peak-1.812),G(x1+(x2-x1)*cos(a),-.169,peak-1.812+.721*sin(a)),.03,4)
                    for j in range(3):
                        disk(G,'Rosett',ivory,k*(2.14+j*1.53),-.214,z-.215,.123,.119,8)
                for k in range(-4,5):
                    a=pi*.5+k*.233
                    p=G(w*cos(a),-.125,z+r*sin(a))
                    q=G((w+.338)*cos(a),-.125,z+(r+.338)*sin(a))
                    line('Krönspets',ivory,p,q,.041,4)
            if s==-1 and entry and not main:
                # The park-side gable has a brick infill below its strip windows.
                rect(G,'Tegelmur','#8A513F',0,-.177,1.571,2*w,.357,3.142)
                rect(G,'Gjutjärnslist',ivory,0,-.36,3.163,2*w,.133,.141)
                rect(G,'Garagedörr','#796F64',0,-.392,1.099,2.275,.153,2.198)
                for k in range(-5,6):
                    rect(G,'Portbräda','#71675F',k*.197,-.496,1.096,.113,.057,2.071)
                for u in [-1.124,0,1.124]:
                    rect(G,'Stålprofil',shade,u,-.537,1.14,.083,.086,2.28)
                for x1 in [-w+.128,w-.128]:
                    rect(G,'Stuprör',ivory,x1,-.369,1.973,.145,.159,3.946)
            if entry and s==1:
                rect(G,'Dörr',ivory,0,-.181,1.56,2.43,.22,3.12)
                for k in [-1,1]:
                    rect(G,'Dörrglas','#263E40',k*.534,-.318,1.93,.89,.075,1.82)
                    rect(G,'Dörrregel',ivory,k*.534,-.36,2.43,.92,.07,.058)
                    rect(G,'Handtag',brass,k*.151,-.396,1.42,.055,.05,.38)
                rect(G,'Överstycke',ivory,0,-.19,3.14,2.72,.35,.17)
                if main:
                    for side_sign in [-1,1]:
                        for j in range(4):
                            for diag in [-1,1]:
                                line('Kryss',ivory,G(side_sign*1.52+diag*.274,-.186,.88+j*.561),G(side_sign*1.52-diag*.274,-.186,.88+(j+1)*.561),.046,4)
                    trace('Solfjäder',ivory,[G(1.47*cos(i*pi/16),-.273,3.23+1.47*sin(i*pi/16)) for i in range(17)],.147,6)
                    for i in range(1,10):
                        line('Solfjäder',ivory,G(0,-.27,3.23),G(1.47*cos(i*pi/10),-.27,3.23+1.47*sin(i*pi/10)),.038)
                    for k in [-1,1]:
                        rect(G,'Skärmtak',shade,k*3.51,-1,3.35,3.64,2.17,.155)
                        for j in [2,5]:
                            line('Skärmtaksstöd',ivory,G(k*j,-1.96,0),G(k*j,-1.96,3.35),.086,8)
    # A deeper rear return on the main barrel, with uninterrupted glazing.
    conservatory(0,0,6.5,11.31,7.86,6.22,30,36,True,True)
    for s in [-1,1]:
        conservatory(s*13.85,pi/2,6.47,7.365,3.74,3.191,20,28,False,False)
        conservatory(s*25.55,0,4.36,8.962,3.74,2.736,15,28,True,False)
    # Summer display. Flared black tubs, metal hoops and segmented fan leaves.
    for sign in [-1,1]:
        for dx,y in [(8.1,-9.41),(14.81,-8.32),(20.28,-9.64)]:
            x=sign*dx
            def rimloop(r,h):
                return [(x+cos(tau*i/12)*r,y+sin(tau*i/12)*r,h) for i in range(12)]
            shell('Trätunna','#292C2A',rimloop(.461,.927),rimloop(.366,0))
            for z in [.157,.736,.918]:
                rr=.386+z*.098
                shell('Järnband','#6B726C',rimloop(rr,z),rimloop(rr,z-.055))
            line('Stam','#886848',(x,y,.804),(x,y,2.684),.103,7)
            for i in range(12):
                a=i*2.399
                t=frame(a,x,y)
                h=2.833+.55*sin(a*3.1)
                u=.451+rand.random()*.32
                line('Bladskaft','#527438',t(0,0,2.419),t(u,0,h),.028,4)
                p=t(u,0,h)
                for j in range(-3,4):
                    v=.121*j
                    length=.72-abs(v)
                    q=t(u+length,v,h+.204+(h-2.8)*.391)
                    tip=t(u+length+.132,v*1.1,q[2]-.26)
                    add('Löv',rand.choice(['#557139','#708745','#3D612C']),[p,t(u+length,v-.072,q[2]),q,t(u+length,v+.072,q[2]),tip],[(0,1,2),(0,2,3),(1,4,2),(2,4,3)])
    # Genombruten fris och konsoler längs de båda skärmtaken.
    for sign in (-1,1):
        for z in (3.085,3.295):
            rect(W,'Fris',ivory,sign*3.51,-13.346,z,3.625,.066,.048)
        for j in range(11):
            x=sign*(1.867+.327*j)
            line('Frisstag',ivory,(x-.139,-13.345,3.292),(x,-13.345,3.088),.023,4)
            line('Frisstag',ivory,(x,-13.345,3.088),(x+.139,-13.345,3.292),.023,4)
        if not low:
            for j in range(10):
                x=sign*(2.02+.327*j)
                line('Takprofil',ivory,(x,-13.372,3.451),(x,-11.522,3.451),.027,5)
    # The cast-iron canopy faces the lawn, not the shrubbery behind the hall.
    for s in [-1]:
        for x in [-5,-2,2,5]:
            for h,rad in [(.35,.168),(2.792,.129),(3.134,.179)]:
                line('Kolonnband',ivory,(x,s*13.27,h-.063),(x,s*13.27,h+.063),rad,8)
            line('Konsol',ivory,(x,s*13.27,2.56),(x,s*12.48,3.351),.054)
            line('Konsol',ivory,(x,s*13.27,2.56),(x+(-1 if abs(x)>3 else 1)*(1 if x>0 else -1)*.674,s*13.27,3.351),.054)
    flush()

historic_landmarks()

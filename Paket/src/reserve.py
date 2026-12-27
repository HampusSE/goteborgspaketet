# Procedural exteriors. Local X runs along a facade, local -Y points out.
def reserve():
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

    start('Gathenhielmska kulturreservatet – trähusgård')
    red='#89382F'
    brown='#6A322C'
    iron='#354047'
    glass='#495866'
    door='#466775'
    white='#EEE9D6'
    granite='#90857B'
    stone=['#837973','#ACA093','#9C9085','#A69581','#A49A8F']
    roof='#AC5432'
    foliage=['#506533','#758542','#48663D','#6F874D']
    def cottage(x,y,t,w,d,z,n,c):
        F=frame(t,x,y)
        h=z+w*.752
        battens=brown if c==red else '#A76932'
        panel(F,'Trähus',c,[(-w,0),(w,0),(w,z),(0,h),(-w,z)],0,2*d)
        rect(F,'Grundmur',granite,0,0,.261,2*w+.13,2*d+.12,.521)
        panel(F,'Tegeltak',roof,[(-w-.45,z-.26),(0,h+.053),(w+.45,z-.26),(w+.45,z-.069),(0,h+.246),(-w-.45,z-.069)],0,2*d+.78)
        rect(F,'Skorsten',white,.53,-d*.61,h+.257,.69,.76,1.66)
        rect(F,'Krona',iron,.53,-d*.61,h+1.12,.781,.847,.156)
        for s in [-1,1]:
            for j in range(14):
                a=j/14
                line('Tegelpannor','#C5794F',F(s*(w+.45)*a,-d-.412,h+.246-(h+.315-z)*a),F(s*(w+.45)*a,d+.412,h+.246-(h+.315-z)*a),.047,4)
            rows=round((2*d+.778)/.27)
            for k in range(rows):
                y0=(2*d+.778)*((k+.5)/rows-.5)
                line('Tegelpanna',rand.choice(['#AF6239','#BB714C','#AC5C39','#C3784B']),F(s*(w+.45),y0,z-.071),F(0,y0,h+.25),.056,4)
            if z>5:
                # The long house on Djurgårdsgatan has a dark recessed dormer.
                G=frame(t+s*pi/2,*F(s*(w-.92),0,0)[:2])
                rect(G,'Takkupa',brown,0,.867,z+1.307,1.773,1.707,1.423)
                rect(G,'Takplåt',iron,0,.973,z+2.013,1.994,2.246,.155)
                rect(G,'Foder',white,0,-.012,z+1.369,1.342,.188,1.061)
                for side in [-1,1]:
                    for j in [-1,1]:
                        rect(G,'Ruta',glass,side*.305,-.124,z+1.369+.235*j,.548,.036,.405)
            rect(F,'Takränna',iron,s*(w+.444),0,z-.17,.135,2*d+.92,.172)
        def window(G,u,a,b,k):
            rect(G,'Foder',brown,u,-.113,a,b+.188,.159,k+.187)
            rect(G,'Karm',white,u,-.183,a,b+.061,.123,k+.06)
            rect(G,'Ruta',glass,u,-.243,a,b-.051,.078,k-.049)
            rect(G,'Mittpost',white,u,-.29,a,.056,.065,k)
            for s in [-1,1]:
                rect(G,'Spröjs',white,u,-.288,a+s*k/6,b,.059,.034)
            rect(G,'Bleck',iron,u,-.206,a-k/2-.063,b+.16,.32,.067)
        def doorway(G,u):
            rect(G,'Portomfattning',brown,u,-.129,1.584,1.61,.189,2.38)
            rect(G,'Port',door if x<0 else '#443A32',u,-.228,1.56,1.31,.102,2.149)
            for j in range(10):
                a=.571+j*.192
                trace('Fiskben','#335552',[G(u-.629,-.283,a),G(u,-.283,a+.382),G(u+.629,-.283,a)],.021,4)
            disk(G,'Vred',iron,u+.427,-.32,1.336,.068,.103,8)
            for j in range(3):
                rect(G,'Trappsteg',stone[2],u,-.803+j*.244,.086+j*.154,1.74-j*.061,.316,.171)
            rect(G,'Skärmtak',brown,u,-.374,2.922,1.838,.764,.156)
            for s in [-1,1]:
                line('Konsol',brown,G(u+s*.64,-.145,2.361),G(u+s*.64,-.651,2.872),.065,4)
                rect(G,'Lyktstolpe',iron,u+.985+s*.079,-.412,2.14,.026,.031,.305)
            rect(G,'Lykta','#F9CF82',u+.985,-.287,2.134,.179,.261,.306)
            for a in [1.971,2.31]:
                rect(G,'Smide',iron,u+.985,-.287,a,.236,.319,.063)
        for i in range(4):
            gable=i%2==0
            front=i==3
            angle=i*pi/2
            D=d if gable else w
            G=frame(t+angle,*F(D*sin(angle),-D*cos(angle),0)[:2])
            b=w if gable else d
            count=round(b*5.2)
            for j in range(count+1):
                u=(2*j/count-1)*b
                high=z+(h-z)*(1-abs(u/b)) if gable else z
                rect(G,'Lockläkt',battens,u,-.018,(high+.51)/2,.057,.086,high-.51)
            if gable:
                trace('Vindskiva',iron,[G(-w-.461,-.41,z-.161),G(0,-.41,h+.174),G(w+.461,-.41,z-.161)],.107,4)
                window(G,0,z+.73,.862,.84)
                for k in [-1,1]:
                    window(G,k*w*.45,1.89,1.15,1.28)
                    if z>5:window(G,k*w*.45,4.59,1.11,1.16)
            else:
                for k in range(n):
                    u=(2*(k+.5)/n-1)*b
                    if front and k==n//2:
                        doorway(G,u)
                        if x<0:
                            panel(G,'Träförstukvist',red,[(u-1.42,2.655),(u+1.42,2.655),(u,3.717)],-.575,1.095)
                            trace('Takplåt',iron,[G(u-1.611,-1.178,2.592),G(u,-1.178,3.857),G(u+1.611,-1.178,2.592)],.151,4)
                            for sign in [-1,1]:
                                rect(G,'Trästolpe',brown,u+sign*1.193,-1.037,1.379,.17,.19,2.757)
                                line('Trästag',red,G(u+sign*1.193,-1.037,2.057),G(u+sign*.628,-1.037,2.695),.087,4)

                    else:window(G,u,1.876,1.26,1.31)
                    if z>5:window(G,u,4.59,1.12,1.03)
                for s in [-1,1]:
                    trace('Stuprör',iron,[G(s*(b-.124),-.261,.141),G(s*(b-.124),-.111,.38),G(s*(b-.124),-.111,z-.483),G(s*(b-.124),-.427,z-.157)],.068,6)
    # The local -X side has the entrance.
    cottage(0,7.63,pi/2,3.54,8.35,5.94,5,red)
    cottage(-10.23,-3.11,pi,3.26,5.77,3.46,5,red)
    cottage(10.47,-1.53,.042,3.149,4.428,3.808,3,'#BA7F3E')
    rect(W,'Gräs','#7A864F',0,0,.034,29.24,24.22,.068)
    def fence(x,y,X,Y):
        length=hypot(X-x,Y-y)
        F=frame(atan2(Y-y,X-x),(x+X)/2,(y+Y)/2)
        n=round(length/.213)
        for j in range(n):
            u=(j+.5-n/2)*length/n
            panel(F,'Spjälor',red,[(u-.078,.053),(u+.078,.053),(u+.078,1.228),(u,1.334),(u-.078,1.228)],0,.074)
        for z in [.33,.939]:
            rect(F,'Slå',brown,0,.077,z,length,.09,.121)
        n=round(length/2)
        for j in range(n+1):
            rect(F,'Stolpe',brown,(j/n-.5)*length,.098,.711,.189,.181,1.422)
    for s in [-1,1]:
        fence(1.33*s,-10.51,14*s,-10.51)
        fence(14*s,-10.51,14*s,11.74)
        fence(14*s,11.74,8.45*s,11.74)
    def path(x,y,X,Y,w):
        d=hypot(X-x,Y-y)
        F=frame(atan2(Y-y,X-x),(x+X)/2,(y+Y)/2)
        rect(F,'Grus','#B5A690',0,0,.069,d,w,.024)
        count=round(d/.473)
        rows=round(w/.33)
        for i in range(count):
            for j in range(rows):
                rect(F,'Gatsten',rand.choice(stone),((i+.5)/count-.5)*d,((j+.5)/rows-.5)*w,.083,d/count-.019,w/rows-.021,rand.uniform(.024,.043))
    path(0,-12.1,0,4.09,2.64)
    path(-6.97,-3.11,-1.32,-3.11,1.98)
    path(1.32,-2.14,7.381,-1.692,1.981)
    # Hexagonal cast-iron pump with a hand lever.
    x,y=-2.59,-1.29
    rect(W,'Brunnsplatta',granite,x,y,.078,1.56,1.45,.156)
    for z,r,h,c in [(.218,.468,.168,iron),(.4,.364,.26,iron),(.994,.302,1.142,iron),(1.54,.392,.123,iron),(1.64,.282,.122,iron),(1.76,.154,.121,iron)]:
        line('Brunn',c,(x,y,z-h/2),(x,y,z+h/2),r,6)
    sphere('Knopp',(x,y,1.891),(.111,.111,.111),iron)
    trace('Pip',iron,[(x,y,1.256),(x+.496,y,1.216),(x+.597,y,1.073)],.064,8)
    trace('Pumphandtag',iron,[(x-.21,y,1.4),(x-.476,y,1.514),(x-.72,y,.72)],.047)
    # Low clipped hedges, small herb beds
    for s in [-1,1]:
        for i in range(7):
            x=s*(2.44+i*.639)
            h=rand.uniform(.844,1.229)
            sphere('Löv', (x,-9.443,h*.571),(.569,.528,h*.554),rand.choice(foliage))
            rect(W,'Planteringslåda',brown,x,3.246,.244,.658,.712,.483)
            sphere('Blad', (x,3.246,.561),(.451,.372,rand.uniform(.218,.489)),rand.choice(foliage))
    # Asymmetric fruit trees and shrubbery behind the open street fence.
    def fruit_tree(x,y,size):
        def p(a,b,z):return (x+a*size,y+b*size,z*size)
        trace('Stam','#54473A',[p(0,0,.061),p(.15,-.115,.87),p(.235,.083,1.67),p(.107,.06,2.521)],.137*size,7)
        for k in range(7):
            a=k*2.399
            r=rand.uniform(.794,1.443)
            h=rand.uniform(2.943,4.354)
            u,v=r*cos(a),r*sin(a)
            trace('Gren','#594535',[p(.155,.04,1.46+k*.146),p(u*.644,v*.644,h*.736),p(u,v,h)],.076*size)
            for j in range(3):
                w=rand.uniform(.587,.961)*size
                sphere('Löv',p(u+.413*cos(2.1*j),v+.413*sin(2.1*j),h+rand.uniform(-.476,.5)),(w,w*.872,w*1.123),rand.choice(foliage))
        sphere('Löv',p(.09,0,4.224),(size,size,size*1.183),'#668244')
    fruit_tree(7.547,-8.146,1.118)
    fruit_tree(-4.688,.966,.936)
    for sx,sy,n in [(-6.363,-8.26,6),(6.563,-7.739,5),(5.864,-.448,4)]:
        for i in range(n):
            h=rand.uniform(.552,1.188)
            sphere('Buske',(sx+rand.uniform(-.216,.216),sy+i*.579,h*.625),(rand.uniform(.485,.766),.652,h*.613),rand.choice(foliage))
    # Matched timber gates left open toward the courtyard
    for s in [-1,1]:
        G=frame(-s*.41*pi,s*1.328,-10.51)
        for j in range(7):
            u=-s*(j+.5)*.181
            rect(G,'Grindspjäla',brown,u,0,.687,.143,.093,1.19)
        for z in [.236,1.114]:
            rect(G,'Grindslå',red,-s*.631,.078,z,1.268,.079,.124)
        line('Snedsträva',red,G(-s*.075,.115,.231),G(-s*1.193,.115,1.121),.062,4)
        for z in [.239,1.108]:
            rect(G,'Gångjärn',iron,-s*.247,-.079,z,.521,.048,.077)
        rect(W,'Grindstolpe',brown,s*1.334,-10.51,.833,.265,.279,1.666)
        rect(W,'Stolphatt',iron,s*1.334,-10.51,1.698,.344,.364,.103)
        for i in range(5):
            x=s*(2.191+i*.771)
            for k in range(3):
                u=x+(k-1)*.16
                h=1.097+.161*sin(i+k)
                line('Stjälk',foliage[0],(u,3.114,.64),(u,3.114,h),.028,4)
                sphere('Blomma',(u,3.114,h),(.097,.098,.086),['#D4776B','#E9CC64','#F7E5D1'][k])
    # Round off the iron pump with a bolted base and top cap
    for j in range(6):
        a=j*pi/3
        line('Bult',iron,(-2.59+.521*cos(a),-1.29+.521*sin(a),.151),(-2.59+.521*cos(a),-1.29+.521*sin(a),.219),.052,6)
    for z,r in [(.519,.36),(1.428,.337),(1.598,.398)]:
        line('Band','#59636A',(-2.59,-1.29,z-.031),(-2.59,-1.29,z+.031),r,6)
    flush()

reserve()

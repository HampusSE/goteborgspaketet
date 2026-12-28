"""Varvet och ostindiefararen. Fria exteriörstudier, mått i meter."""
start('Eriksbergskranen')
red='#BB3822';shade='#902A20';sunred='#DD4C25';dark='#392F31';metal='#6E6461';cream='#F7E5BC';yellow='#F0AB3C'
def beam(p,q,w,d,c):
    a,b=Vector(p),Vector(q)
    box('Stålbalk',(a+b)*.5,(w,d,(b-a).length),c,0,(b-a).to_track_quat('Z','Y'))
mesh('Huvudbalk',[(x,y,z) for z,r in [(73,2.1),(81,4.2)] for x,y in [(-60,-r),(60,-r),(60,r),(-60,r)]],cf,red)
for s in (-1,1):
    for y,z in [(4.18,81),(2.14,73.11),(4,82.04)]:
        box('Fläns',(0,s*y,z),(120,.17,.15),shade)
    for i in range(-30,31):
        box('Räcke',(2*i,s*4,81.56),(.075,.075,1.12),dark)
    for i in range(-9,10):
        if abs(i)<=4:continue
        beam((i*6,s*2.15,73),(i*6,s*4.25,81),.09,.08,sunred)
    label('E R I K S B E R G',(0,s*3.26,77.24),6.94,'#FFF9EF',(pi/2+.257,0,pi if s==1 else 0))
    x=s*53.925
    box('Underrede',(x,0,3.8),(3.8,31,2.32),red)
    for k in (-1,1):
        for j in range(6):
            y=k*(9.6+j*1.41)
            cyl('Rälshjul',(x,y,.71),.71,2.9,dark,(0,pi/2,0),12)
            box('Boggi',(x,y,1.95),(3.2,1.31,1.52),shade)
        beam((x,k*12.78,4.4),(x,k*.88,73.56),3.7 if s>0 else 2.7,2.93,red)
        beam((x+s*1.4,k*12.78,4.4),(x+s*1.4,k*.88,73.56),.21,3.12,sunred)
    box('Bärlager',(x,0,72.4),(4.86,5.51,2.72),shade)
    if s>0:
        for i in range(15):
            z=5+i*4.12;y=11.14-i*.705
            beam((x,(-1)**i*y,z),(x,-(-1)**i*(y-.705),z+4.12),.76,.29,shade)
            box('Avsats',(x,(-1)**i*y,z),(1.6,1.6,.24),metal)
        box('Hiss',(x+2.18,1.8,67.1),(1.56,1.63,9.23),shade)
# Overhead service footway and the maintenance ladders at its ends.
for side in [-1,1]:
    box('Servicebrygga',(0,side*3.48,81.14),(119.7,1.08,.22),'#734032')
    for j in range(2):
        box('Ledstång',(0,side*3.996,81.56+.51*j),(119.95,.067,.067),'#E9683A')
    for x in [-57.81,57.81]:
        box('Ändplåt',(x,side*4.29,80.75),(4.1,.14,.63),'#E35939')
        box('Signalljus',(x,side*3.81,82.48),(.27,.29,.62),'#EE6141')
        for xoff in [-.84,.84]:
            beam((x+xoff,side*4.36,80.99),(x+xoff,side*2.35,73.54),.11,.142,shade)
for z,x in [(82.1,17),(71.43,-26)]:
    box('Tralla',(x,0,z),(9,9,2.15),shade)
    box('Vinsch',(x,0,z+1.6),(5,5,1.25),sunred)
    for s in (-1,1):
        box('Hytt',(x,s*4,z-1.6),(2.89,2.06,2.57),red)
        box('Glas',(x,s*4,z-1.36),(2.94,2.11,1.25),'#243844')
        for k in (-1,1):rod('Lyftlina',(x+2*k,s*2.74,z-1),(x+k,s*.65,z-16),.063,dark)
    box('Lyftblock',(x,0,z-16),(3.2,2,1.23),yellow)
    rod('Krok',(x,0,z-16),(x,0,z-18.2),.36,dark)
    box('Ok',(x,0,z-18.43),(7.7,1.64,.82),yellow)
    for k in [-1,0,1]:box('Lyftdon',(x+k*3.3,0,z-19.32),(1.24,2.09,1.4),dark)
    for side in (-1,1):
        for t in range(-2,3):
            box('Hyttpost',(x+t*.675,side*5.09,z-1.36),(.086,.09,1.35),red)
        box('Servicebrygga',(x,side*5.22,z-2.85),(5.25,1.04,.17),metal)
        box('Räcke',(x,side*5.69,z-1.77),(5.25,.085,.095),yellow)
        for t in range(-2,3):box('Räcke',(x+1.23*t,side*5.69,z-2.29),(.076,.083,1.11),yellow)
        cyl('Trumma',(x,side*2.85,z+.99),.53,4.27,dark,(0,pi/2,0),12)
        for t in (-1,1):cyl('Fläns',(x+t*2.16,side*2.85,z+.99),.66,.25,metal,(0,pi/2,0),14)
for side in [-1,1]:
    box('Räl',(side*53.925,0,-.076),(.673,34.4,.155),metal)
    for t in [-1,1]:
        box('Räcke',(side*53.925,t*3.67,81.62),(11,.067,.067),yellow)
        for j in range(6):
            y=t*(9.6+j*1.41)
            cyl('Nav',(side*55.41,y,.71),.35,.2,sunred,(0,pi/2,0),10)
    if not low:
        for i in range(23):
            h=5+i*2.94
            y=12.78-(h-4.4)*.1721
            beam((side*53.925,y-1.5,h),(side*53.925,y+1.5,h+.5),3.12 if side<0 else 3.93,.085,shade)
for i in range(2):
    yy=1.6+i*.91
    beam((56.18,yy,5),(56.18,yy,73),.16,.16,metal)
for j in range(0,132,2 if low else 1):
    box('Stege',(56.18,2.055,5+j*.515),(.09,1,.085),metal)
start('Ostindiefararen Götheborg')
wood='#623729';tar='#252325';gold='#D29B46';navy='#163557';canvas='#E6DDC5';rope='#504236';spar='#9B6738'
# Sections from stern to beakhead, breadth and sheer.
stations=[(-23.5,3.64,2.55),(-21,4.12,2.11),(-17,4.72,1.33),(-13,5.13,.77),(-8,5.38,.26),(-3,5.5,.04),(2,5.5,0),(7,5.46,.06),(11,5.33,.24),(15,5.09,.51),(18,4.52,.88),(20,3.69,1.18),(22,2.48,1.53),(23.5,.18,2.06)]
def section(x):
    for (x1,w1,h1),(x2,w2,h2) in zip(stations,stations[1:]):
        if x1<=x<=x2:
            t=(x-x1)/(x2-x1)
            return w1+(w2-w1)*t,h1+(h2-h1)*t
bands=[(-5.1,.07,'#59352B'),(-4.52,.53,'#754134'),(-3.15,.84,'#814837'),(-1.35,.96,'#683128'),(.26,1,tar),(.65,1.008,wood),(1.21,1.015,tar),(1.57,1.021,'#AD6737'),(2.84,1,tar),(3.22,.994,wood),(3.95,.964,tar),(4.24,.961,navy),(5.09,.915,gold),(5.24,.912,navy)]
def hp(i,j,s):
    x,w,h=stations[i];z,k,c=bands[j]
    return (x+max(-x-15,0)*max(-z/7,0)*.62,w*k*s,z+h*max(0,min(1,(z+.6)/2)))
for s in [-1,1]:
    for j in range(len(bands)-1):
        mesh('Bordläggning',[hp(i,k,s) for i in range(len(stations)) for k in (j,j+1)],[(i,i+2,i+3,i+1) if s<0 else (i,i+1,i+3,i+2) for i in range(0,2*len(stations)-2,2)],bands[j][2])
    for i,(x,w,h) in enumerate(stations[:-1]):
        p,q=hp(i,-1,s),hp(i+1,-1,s)
        rod('Reling',p,q,.107,gold)
        rod('Överliggare',Vector(p)+Vector((0,0,.68)),Vector(q)+Vector((0,0,.68)),.077,wood)
        for t in (0,.25,.5,.75):
            a=Vector(p).lerp(Vector(q),t)
            rod('Stötta',a,a+Vector((0,0,.68)),.049,wood)
    for x in range(-18,19,3):
        w,h=section(x);a=s*atan((section(x+.25)[0]-section(x-.25)[0])*2)
        box('Kanonport',(x,s*w*1.018,h+2.23),(.94,.18,.94),tar,0,(0,0,a))
        box('Lucka',(x,s*w*1.055,h+2.79),(1,.57,.1),'#963F29',0,(s*.42,0,a))
        cyl('Kanon',(x,s*(w+.29),h+2.23),.153,.67,'#393637',(pi/2,0,0),8)
        if -17<x<16:box('Ventil',(x,s*w*.965,h+4.63),(.54,.18,.48),tar,0,(0,0,a))
for j in [0,-1]:
    mesh('Däck',[(x,y,z) for i in range(len(stations)) for x,y,z in (hp(i,j,1),hp(i,j,-1))],[(i,i+1,i+3,i+2) if j==-1 else (i,i+2,i+3,i+1) for i in range(0,2*len(stations)-2,2)],'#B28759' if j<0 else '#462A20')
for i in [0,-1]:
    for j in range(len(bands)-1):
        mesh('Spegel',[hp(i,j,-1),hp(i,j,1),hp(i,j+1,1),hp(i,j+1,-1)],[(0,1,2,3) if i==-1 else (0,3,2,1)],bands[j][2])
box('Akterkastell',(-20.65,0,7.36),(5.89,7.66,2.99),navy)
for z in [6.08,7.03,8.43,8.9]:
    box('Listverk',(-20.68,0,z),(6,7.87,.13),gold)
for i in range(-3,4):
    box('Kajuta',(-23.66,i,7.74),(.12,.87,1.12),gold)
    box('Glas',(-23.74,i,7.74),(.12,.72,.92),'#283A42')
    box('Spröjs',(-23.82,i,7.74),(.05,.074,.96),gold)
for s in [-1,1]:
    for i in range(5):box('Sidofönster',(-22.94+i*1.09,s*3.84,7.74),(.79,.12,.98),'#202E3B')
label('G Ö T H E B O R G',(-23.63,0,6.54),.63,gold,(pi/2,0,-pi/2))
for x in [-7,6,16]:
    box('Lucka',(x,0,5.21+section(x)[1]),(3.2,3,.77),wood)
    for j in range(8):box('Galler',(x,-1.3+.36*j,5.66+section(x)[1]),(3,.19,.16),spar)
def cloth(tag,point,n,m):
    v=[point(i/n,j/m) for j in range(m+1) for i in range(n+1)]
    f=[(k,k+1,k+n+2,k+n+1) for j in range(m) for k in range(j*(n+1),j*(n+1)+n)]
    mesh(tag,v,f,canvas)
    for i in range(0,n+1,3):
        if low:continue
        for j in range(m):rod('Våd',point(i/n,j/m),point(i/n,(j+1)/m),.017,'#BFAF8E')
def square(x,z,width,drop):
    def pt(u,v):
        y=(u-.5)*width*(1+.16*v)
        # Vinden fyller seglet mellan liken. Underliket lyfter mellan skothornen.
        belly=drop*.235*sin(pi*v)*(.35+.65*sin(pi*u))
        seam=.068*sin(9*pi*u)*sin(pi*v)
        return (x+.31+.34*y+belly+seam,y,z-drop*v+drop*.111*sin(pi*u)*v)
    rod('Rå',pt(-.054,0),pt(1.054,0),.142,tar)
    cloth('Råsegel',pt,10 if low else 14,6 if low else 8)
    if not low:
        for i in range(14):
            rod('Underlik',pt(i/14,1),pt((i+1)/14,1),.044,rope)
        for t in (0,1):
            for j in range(8):
                rod('Sidolik',pt(t,j/8),pt(t,(j+1)/8),.042,rope)
            rod('Skot',pt(t,1),(x-2.41,4.21*(2*t-1),6.31),.039,tar)
        for i in range(1,10):
            a=Vector(pt(i/10,.74))
            rod('Revsejsing',a,a+Vector((.12,.032,-.34)),.028,'#9F8560')
    for t in (0,1):
        rod('Brass',pt(t,0),(x-7,4*(2*t-1),7.51),.031,rope)
        rod('Dirk',pt(t,0),(x,0,z+3.33),.036,rope)
for x,H,rig in [(-14,32,[(25,11,7)]),(-1,47,[(23,20.72,11.44),(35,15.2,10.94),(42.5,9.41,6.5)]),(13,42,[(20.5,17.35,10.6),(31.5,13,9.83),(38,8.2,5.58)])]:
    z0=rig[0][0]
    for za,zb,rad in [(5,z0+.96,.37),(z0,H*.82,.244),(H*.81,H,.139)]:
        cyl('Mast',(x,0,(za+zb)/2),rad,zb-za,spar,n=10)
        for j in range(5):cyl('Järnband',(x,0,za+(zb-za)*j/5),rad+.023,.149,tar,n=10)
    for z,rad in [(z0-.57,1.93),(H*.8,1.12)]:cyl('Märs',(x,0,z),rad,.36,tar,n=12)
    for s in (-1,1):
        a,b=Vector((x-3.15,s*section(x-3.15)[0],4.49+section(x-3.15)[1])),Vector((x+.85,s*section(x+.85)[0],4.49+section(x+.85)[1]))
        p=Vector((x,s*1.41,z0-.59))
        for k in range(6):rod('Vant',a.lerp(b,k/5),p+Vector(((k-2.5)*.24,0,0)),.051,tar)
        for k in range(1,26,3 if low else 1):rod('Vevling',a.lerp(p-Vector((.6,0,0)),k/26),b.lerp(p+Vector((.6,0,0)),k/26),.023,rope)
        rod('Stag',(x,0,H-1),a,.045,tar)
    for z,w,d in rig:square(x,z,w,d)
    if not low:
        # De övre vanten, med vevlingar och stag från märsen till salningen.
        for sign in (-1,1):
            left=Vector((x-1.24,sign*1.14,z0-.53))
            right=Vector((x+1.24,sign*1.14,z0-.53))
            peak=Vector((x,sign*.27,H*.8))
            for j in range(4):
                rod('Märsvant',left.lerp(right,j/3),peak+Vector(((j-1.5)*.142,0,0)),.038,tar)
            for j in range(1,15):
                rod('Vevling',left.lerp(peak-Vector((.213,0,0)),j/15),right.lerp(peak+Vector((.213,0,0)),j/15),.023,rope)
rod('Bogspröt',(16,0,5.5),(34.5,0,13),.241,spar)
rod('Klyvarbom',(29,0,10.8),(37.4,0,14.2),.159,tar)
for a,b in [((-14,0,31),(-1,0,22)),((-1,0,46),(13,0,32)),((13,0,41),(37.4,0,14.2)),((13,0,32),(32.4,0,12.1)),((-1,0,35),(13,0,20))]:
    rod('Stag',a,b,.052,tar)
def tri(a,b,c):
    a,b,c=map(Vector,(a,b,c))
    def pt(u,v):return a.lerp(b,u).lerp(c,v)+Vector((0,.93*sin(pi*u)*(1-v),0))
    v=[pt(i/8,j/6) for j in range(6) for i in range(9)]+[tuple(c)]
    mesh('Stagsegel',v,[(j*9+i,j*9+i+1,j*9+i+10,j*9+i+9) for j in range(5) for i in range(8)]+[(45+i,46+i,54) for i in range(8)],canvas)
tri((15,0,35),(35,0,13.7),(19,0,12))
tri((-14.4,0,11),(-26,0,17),(-15,0,21))
rod('Mesan',(-26,0,17),(-13,0,21.8),.112,spar)
rod('Flaggstång',(-22,0,8.9),(-24,0,15.2),.086,tar)
for i in range(8):
    for j in range(5):
        def flag(u,v):return (-24+.086*v-.697*u,.51*sin(u*.98),15.14-.62*v-.105*u+.13*sin(.74*u))
        mesh('Flagga',[flag(i,j),flag(i+1,j),flag(i+1,j+1),flag(i,j+1)],[(0,1,2,3)],'#F9C52A' if i==2 or j==2 else '#125E9D')

# Aktergalleri, lyktor, ankarstockar och däcksspel.
for sign in [-1,1]:
    for j in range(5):
        x=-22.94+1.09*j
        for dx in [-.46,0,.46]:box('Spröjs',(x+dx,sign*3.936,7.74),(.061,.083,1.18),gold)
        box('Spröjs',(x,sign*3.944,7.82),(.97,.062,.07),gold)
    for j in range(12):
        box('Bordläggning',(-23.69,sign*(j+.5)*.298,8.69),(.18,.067,.41),gold)
    rod('Lanternstöd',(-23,sign*3.4,8.94),(-23.32,sign*3.64,9.89),.079,tar)
    cyl('Lykta',(-23.32,sign*3.64,10.07),.27,.64,'#FDD997',n=6)
    for z in [9.754,10.384]:cyl('Brons',(-23.32,sign*3.64,z),.34,.097,gold,n=6)
    for j in range(6):
        a=tau*j/6
        rod('Ribba',(-23.32+.27*cos(a),sign*3.64+.27*sin(a),9.78),(-23.32+.27*cos(a),sign*3.64+.27*sin(a),10.34),.032,tar)
    rod('Ankarstock',(16,sign*5.46,2.84),(19,sign*5.11,5.87),.156,tar)
    rod('Ankare',(15.12,sign*5.48,4.04),(16.93,sign*5.48,2.14),.139,tar)
    for x,z in [(15.12,4.04),(16.93,2.14)]:
        rod('Ankare',(x,sign*5.48,z),(x+.54,sign*5.48,z+.29),.171,tar)
    rod('Ankare',(18,sign*4.29,4.98),(18,sign*6.09,4.98),.129,wood)
    for x in range(-18,19,3):
        w,h=section(x)
        cyl('Kanon',(x,sign*(w+.62),h+2.23),.18,.096,'#3D3936',(pi/2,0,0),10)
        cyl('Mynning',(x,sign*(w+.678),h+2.23),.112,.022,'#141921',(pi/2,0,0),10)
if not low:
    for s in [-1,1]:
        for i in range(len(stations)-1):
            for j in [1,2,4,6,8,10]:
                a,b=Vector(hp(i,j,s)),Vector(hp(i+1,j,s))
                rod('Nåt',a,b,.027,'#3B2924')
    for x in [-10,9]:
        h=section(x)[1]
        cyl('Gångspel',(x,0,h+5.68),.497,1.49,'#673A29',n=12)
        for z in [5,5.84,6.32]:cyl('Järnband',(x,0,h+z),.565,.139,tar,n=12)
        for j in range(4):rod('Bom',(x-1.42*cos(j*pi/4),-1.42*sin(j*pi/4),h+6.153),(x+1.42*cos(j*pi/4),1.42*sin(j*pi/4),h+6.153),.071,spar)
# Gilded bow, stem and beakhead, two spritsails, masthead pennant.
rod('Förstäv',(23.27,0,-1.13),(23.74,0,8.314),.267,wood)
for s in (-1,1):
    for k in range(3):
        q=[(18.9,s*4.16,4.52+.58*k),(21.83,s*2.87,4.88+.611*k),(24.4,s*1.03,5.87+.566*k),(26.42,s*.38,8.73+.35*k)]
        for a,b in zip(q,q[1:]):rod('Gallionslist',a,b,.107,gold)
    for k in range(6):
        x=19.45+k*.86
        rod('Galjon',(x,s*(4.08-.48*k),4.56+k*.216),(x+.46,s*(3.92-.48*k),5.87+k*.216),.062,navy)
    rod('Stampstag',(23.47,s*.33,3.98),(36.62,s*.37,13.83),.049,tar)
sphere('Gallionsfigur',(26.61,0,9.28),(.67,.47,.97),'#A8733E')
sphere('Lejon',(26.92,0,10.05),(.48,.43,.45),gold)
for k in range(15):
    rod('Bogsprötsnät',(22.91+k*.647,-1.166+.056*k,7.44+.36*k),(22.91+k*.647,1.166-.056*k,7.44+.36*k),.048,rope)
square(30.22,10.98,10.65,5.79)
for k in range(12):
    def pp(j,d):return (-1-1.11*j,.50*sin(j*.76),46.97-.154*j+.53*sin(.56*j)-d*(1.638-.118*j))
    mesh('Vimpel',[pp(k,0),pp(k+1,0),pp(k+1,1),pp(k,1)],[(0,1,2,3)],'#215479' if k!=2 else '#DAA044')

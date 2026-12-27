"""Göteborgs hamninlopp, universitet och Lindholmen."""
def goteborg_river():
    from random import Random
    rng=Random(1653)
    navy='#263739'
    panes=['#476373','#567B88','#66878E','#59767E','#57737E','#7F938F']
    pale='#E7DBC2'
    stone=['#A99A86','#978878','#928475','#B19D87','#A0897A','#9B8C78']
    signs=(-1,1)
    def B(x,y,z,w,d,h,c,a=0):
        name='Murverk' if c in stone else 'Tegel' if c in ('#91402D','#BEA47D') else 'Volym'
        box(name,(x,y,z),(w,d,h),c,rot=(0,0,a))
    def face(p,c):
        name="Murverk" if c in stone else "Glas" if c in panes else "Keramik" if c.startswith(("#B","#D","#E","#A")) else "Fält"
        mesh(name,p,[tuple(range(len(p)))],c)
    def ring(x,y,r,z,t):
        return x+r*sin(t),y-r*cos(t),z
    def hip(x,y,z,w,d,h,u,v,c):
        points=[(x+i*dx/2,y+j*dy/2,Z) for dx,dy,Z in ((w,d,z),(u,v,z+h)) for i,j in ((-1,-1),(1,-1),(1,1),(-1,1))]
        mesh("Valm",points,[(3,2,1,0),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)],c)
    def arch(x,y,z,w,h,ang,col):
        def p(u,v):return x+u*cos(ang),y+u*sin(ang),z+v
        face([p(-w/2,0),p(w/2,0)]+[p(w/2*cos(t*pi/8),h-w*.39+w*.39*sin(t*pi/8)) for t in range(9)],col)
    def beam(p,q,w,d,c):
        a,b=Vector(p),Vector(q)
        box("Balk",(a+b)*.5,(w,d,(b-a).length),c,rot=(b-a).to_track_quat('Z','Y'))
    start("Nya Älvsborgs fästning")
    green=['#83834A','#83854D','#7F844B','#81864B','#87894F']
    clay='#A05440'
    roof='#8E3828'
    # Rundslipade hällar, vattenlinje z = 0. Den långsmala östdelen
    # har en grundare strand än den bastionsförsedda västra delen.
    count=146
    levels=[]
    for i in range(count):
        a=i*tau/count
        r=(abs(cos(a))**3.25+abs(sin(a))**3.25)**(-1/3.25)
        shore=1+.031*sin(8*a)+.014*cos(17*a)-.025*sin(3*a)
        q=1.0-.141*max(0,sin(a))
        def xy(w,d,z):return w*r*sin(a)*shore,d*q*r*cos(a)*(-shore),z
        levels.append([xy(rng.uniform(98,102),rng.uniform(56,58),0),xy(97,55.8,rng.uniform(.56,1.52)),xy(94,53.3,rng.uniform(2.11,3.43)),xy(92,52,3.55)])
    for i in range(count):
        a,b=levels[i-1],levels[i]
        for j in (0,1,2):
            palette=stone if j<2 else stone+['#8D8C59','#817D50','#ACA167']
            face([a[j],b[j],b[j+1]],rng.choice(palette))
            face([a[j],b[j+1],a[j+1]],rng.choice(palette))
        face([a[3],b[3],(0,0,3.55)],'#818845')
        # Close the island below the foundations. Reverse the coastline for a downward normal.
        face([b[0],a[0],(0,0,0)],stone[2])
        if not low and i%3:
            X,Y,Z=a[2]
            scale=rng.uniform(1.37,3.07)
            sphere("Häll",(X,Y,Z*.62),(1.6*scale,scale,1.21),rng.choice(stone))
    def rampart(outline,cx,cy,top,fac):
        for i,(x,y) in enumerate(outline):
            xx,yy=outline[(i+1)%len(outline)]
            dx,dy=xx-x,yy-y
            L=hypot(dx,dy)
            a=atan2(dy,dx)
            def p(u,off,z):return (x+u*cos(a)+off*sin(a),y+u*sin(a)-off*cos(a),z)
            q=(cx+(x-cx)*fac,cy+(y-cy)*fac,top)
            qq=(cx+(xx-cx)*fac,cy+(yy-cy)*fac,top)
            face([p(0,0,top),p(L,0,top),qq,q],rng.choice(green))
            face([q,qq,(*qq[:2],3.54),(*q[:2],3.54)],stone[2])
            B(*p(L/2,0,top-.24),L+.16,.39,.45,stone[1],a)
            B(*p(L/2,0,top+.08),L+.14,.45,.17,green[2],a)
            rows=round((top-3.54)/.87)
            for j in range(rows):
                lo=3.54+j*(top-3.54)/rows
                hi=lo+(top-3.54)/rows
                n=max(1,round(L/1.82))
                cuts=[0]+[L*(k+rng.uniform(-.14,.14)-.39*(j%2))/n for k in range(1,n)]+[L]
                for l,r in zip(cuts,cuts[1:]):
                    face([p(l,0,lo),p(r,0,lo),p(r,0,hi),p(l,0,hi)],rng.choice(stone))
            if L>18 and L<41:
                arch(*p(L/2,.045,3.55),2.1,3.1,a,stone[3])
                arch(*p(L/2,.06,3.55),1.46,2.7,a,navy)
    outer=[]
    for i in range(5):
        for delta,R in ((-.292,34),(-.231,39),(0,48.5),(.231,39),(.292,34)):
            a=i*tau/5+delta+pi/5
            outer.append((-37+R*cos(a)*1.045,R*sin(a)))
    # Kurtinen österut möter kapelltornet.
    outer[-1]=(3,-11.2)
    outer[0]=(3,11.2)
    rampart(outer,-37,0,11.1,.735)
    rampart([(3,-30),(61,-30),(79,-34),(88,-16),(75,-10),(75,10),(88,16),(79,34),(61,30),(3,30)],45,0,8.35,.8)
    # Fredstak över tre av huvudverkets kurtiner.
    for i in (0,1,2,3):
        x,y=outer[5*i+4]
        xx,yy=outer[(5*i+5)%25]
        a=atan2(yy-y,xx-x)
        L=hypot(xx-x,yy-y)+3.5
        X,Y=(x+xx)/2-3.2*sin(a),(y+yy)/2+3.2*cos(a)
        B(X,Y,12.59,L,6.6,3.02,'#823C2D',a)
        for side in signs:
            box("Fredstak",(X-side*1.77*sin(a),Y+side*1.77*cos(a),15.08),(L+.72,4.27,.25),roof,rot=(-side*.54,0,a))
            for k in range(5):
                s=(k-2)*L/5
                B(X+s*cos(a)-side*3.36*sin(a),Y+s*sin(a)+side*3.36*cos(a),12.65,.85,.11,1.15,stone[3],a)
    # Kapelltorn i sten med tegelpartier och vit list.
    B(3,0,13,16,16,19,clay)
    B(3,0,8,16.18,16.18,9,stone[1])
    for i in range(4):
        a=pi*i/2
        def p(u,r,z):return 3+u*cos(a)+r*sin(a),u*sin(a)-r*cos(a),z
        for sign in signs:
            B(*p(6.76*sign,8.25,13.07),3.01,1.65,19.1,stone[1],a)
            for j in range(23):
                for k in (-.99,0,.99):
                    B(*p(6.76*sign+k,9.108,3.97+j*.81),.98,.09,.799,rng.choice(stone),a)
            for z in ((13.5,17.74) if i%2==0 else (12.83,15.77,18.79)):
                arch(*p(sign*3.27,8.04,z),1.88,1.53,a,'#462E27')
        for k in range(14):
            def arc(j):
                return p(-5.3+10.6*j/14,8.16,19.1+1.93*sin(pi*j/14))
            if i%2==0:
                beam(arc(k),arc(k+1),.29,.31,pale)
                aa,bb=arc(k),arc(k+1)
                face([aa,bb,(*bb[:2],22.36),(*aa[:2],22.36)],pale)
        arch(*p(0,8.14,3.55),4.8,5.75,a,pale)
        arch(*p(0,8.18,3.55),3.65,5.21,a,navy)
    B(3,0,22.64,18.55,18.55,.76,pale)
    hip(3,0,23,19.1,19.1,4.5,6.6,6.6,'#B95434')
    B(3,0,28.38,6.1,6.1,1.8,pale)
    hip(3,0,29.28,7.22,7.22,1.85,.21,.21,roof)
    cyl("Stång",(3,0,34.23),.092,6.42,pale,n=8)
    # Sammanhängande, veckad flagga och förgylld toppkula.
    sphere("Toppkula",(3,0,37.57),(.16,.16,.16),'#C19D58')
    for i in range(12):
        def flag(k,h):return 3+.342*k,.46*sin(k*.54),34.72+h-.31*sin(.14*k)
        face([flag(i,0),flag(i+1,0),flag(i+1,2.47),flag(i,2.47)],'#BD9434')
        face([flag(i,2.47),flag(i+1,2.47),flag(i+1,0),flag(i,0)],'#BD9434')
    for i in range(4):
        a=pi*i/2
        def tower(u,r,z):return 3+u*cos(a)+r*sin(a),u*sin(a)-r*cos(a),z
        B(*tower(0,9.18,22.26),18.3,.27,.25,stone[4],a)
        B(*tower(0,9.39,23.01),18.86,.24,.14,pale,a)
        B(*tower(0,3.07,28.92),6.31,.26,.23,stone[3],a)
        arch(*tower(0,3.09,27.75),.91,.92,a,navy)
        B(*tower(0,8.29,9.68),.54,.48,.72,navy,a)
        B(*tower(0,8.55,9.7),.33,.14,.53,"#FFD299",a)
        for k in (-2.47,0,2.47):
            arch(*tower(k,8.13,11.1),1.04,.51,a,navy)
        for k in range(18):
            B(*tower(k-8.5,9.35,22.59),.28,.19,.3,stone[0],a)
        for k in (-1,1):
            beam(tower(9.47*k,9.47,23.06),tower(3.3*k,3.3,27.57),.138,.14,"#D5916C")
    for X,Y,L in ((46,12,25),(34,-13,15),(-37,6,18),(-43,-9,15)):
        B(X,Y,5.4,L,7,3.8,pale)
        hip(X,Y,7.3,L+.5,7.6,2.4,L-3,.12,'#C16A3B')
        for i in range(5):
            arch(X+L*(i-2)/6,Y-3.54,4.32,1.36,1.97,0,navy)
    B(26,-41,3.61,4.61,23,.32,stone[1])
    B(26,-59.52,2.32,4.61,15,.34,'#84654B')
    B(26,-67,2.33,30,4,.37,'#836547')
    for i in range(8):
        B(26,-52.5-i*.52,3.61-i*.16,4.65,.56,.27,stone[4])
    for i in range(15):
        cyl("Påle",(12+i*2,-68.5,1.42),.21,2.84,navy,n=8)
        cyl("Fender",(12+i*2,-69.15,1.72),.58,.33,navy,(pi/2,0,0),n=10)
    # Låg grusgång som ansluter bryggan till fästningen.
    B(26,-41,3.722,4.27,22,.114,stone[3])
    B(33,-5,3.57,36,3.4,.08,stone[3])
    B(46,2,3.57,3.4,15,.09,stone[3])
    B(-19,0,3.573,35,3.6,.083,stone[3])
    B(-36,-1,3.57,3.6,12,.08,stone[3])
    for i in range(92):
        ang=rng.choice((1,2,3,4,5))*1.12+rng.random()*.54
        x,y=85*sin(ang),-45*cos(ang)
        h=rng.uniform(1.31,3.14)
        sphere("Vegetation",(x,y,3.37+h*.42),(h,h*.9,h*.78),rng.choice(('#465C36','#5C733F','#657843')))

    # Fånggårdens putsade längor och tegelkasematt.
    B(-25.5,-16.2,5.49,15.34,6.51,3.9,pale)
    hip(-25.5,-16.2,7.44,15.96,7.23,2.4,11.3,.16,'#BC5A38')
    for i in range(5):
        B(-31.5+i*3,-19.49,5.56,1.12,.122,1.55,navy)
        B(-31.5+i*3,-19.59,5.56,.067,.053,1.52,stone[4])
    B(-8.1,-13.5,6.41,7.18,13.8,5.78,'#91402D')
    B(-8.1,-13.5,9.43,7.54,14.2,.27,'#642E21')
    for k in range(4):
        arch(-4.46,-18.54+3.4*k,4.52,1.37,2.18,pi/2,navy)
    # Det valmade taket över magasinet vid hornverket.
    B(64.42,8,6.23,10.43,18.8,5.44,pale)
    hip(64.42,8,8.88,11.1,19.58,2.16,8.87,18.74,'#B95434')
    hip(64.42,8,11.04,9.14,18.98,2.32,.19,17.49,'#B65C3E')
    for t in signs:
        B(64.42+t*2.39,-1.47,7.55,1.17,.146,1.48,navy)
        arch(64.42+t*2.39,-1.51,3.55,1.77,2.93,0,'#614438')
        B(64.42,8+t*4.86,13.17,.95,.98,2.09,stone[1])
    for i in range(4):
        B(69.71,1.66+i*4.31,6.25,.134,1.39,1.51,navy)
    # Markera brovalvet, kajens pålar och porten i hornverket.
    arch(26,-30.22,3.66,6.17,4.27,0,stone[3])
    arch(26,-30.26,3.66,4.78,3.8,0,navy)
    for k in range(9):
        B(24.23+k*.44,-30.314,4.79,.402,.067,2.11,"#6F503B")
    for h in (4.11,5.51):B(26,-30.37,h,4.04,.087,.11,navy)
    for x in (24.13,27.87):
        for j in range(10):
            cyl("Bryggstolpe",(x,-32.5-2.1*j,4.23),.11,.94,"#694F3F",n=8)
        beam((x,-32.5,4.64),(x,-51.4,4.64),.106,.108,navy)
    for j in range(15):
        cyl("Fendercentrum",(12+j*2,-69.325,1.72),.31,.04,"#5B5447",(pi/2,0,0),n=10)
    for x in (14,22,30,38):
        cyl("Pollare",(x,-68.05,2.94),.21,.83,navy,n=8)
        cyl("Pollarring",(x,-68.05,3.34),.28,.13,navy,n=8)
    # Takåsar, skorstenar och dörrar till gårdshusen.
    for X,Y,L in ((46,12,25),(34,-13,15),(-37,6,18),(-43,-9,15)):
        B(X,Y,9.74,L-2.84,.31,.22,roof)
        B(X+L*.27,Y,9.61,.94,.96,2.39,stone[3])
        B(X+L*.27,Y,10.88,1.13,1.09,.24,roof)
        arch(X,Y-3.59,3.55,2.24,2.93,0,stone[2])
        arch(X,Y-3.63,3.55,1.82,2.74,0,'#614438')
    if not low:
        for i in range(33):
            B(12+i*.885,-66.95,2.535,.835,3.83,.07,('#967157','#A57D5B','#926F56')[i%3])
        for j in range(6):
            # Mörka, stiliserade museipjäser längs den inre gården.
            if j in (0,5):continue
            x=-54-j*.31
            y=(j-2.5)*3.9
            B(x,y,4.07,2.22,1.12,.28,'#7D533B')
            for t in signs:
                cyl("Hjul",(x,y+t*.65,4.16),.61,.13,'#6B4632',(pi/2,0,0),12)
                cyl("Nav",(x,y+t*.74,4.16),.19,.17,navy,(pi/2,0,0),8)
            rod("Museipjäs",(x+1.01,y,4.7),(x-1.6,y,4.99),.22,navy)

    # Längs vallen finns låga bröstvärn med öppningar ut mot vattnet.
    for i in (0,2,3):
        x,y=outer[5*i+2]
        for shift in (-1,1):
            X,Y=outer[5*i+2+shift]
            a=atan2(Y-y,X-x)
            for k in range(3):
                B(x+(X-x)*(.19+.31*k),y+(Y-y)*(.19+.31*k),11.73,2.77,1.061,1.19,stone[k],a)
    start("Pedagogen – Hus A")
    # Äldre hus med två raka flyglar och rundad bakre del.
    cream='#E2D6BA'
    brick='#BEA47D'
    cap='#48494A'
    def wing(x,y,phi,n,w,z0=0):
        def p(u,v,z):
            return x+u*cos(phi)+v*sin(phi),y+u*sin(phi)-v*cos(phi),z
        B(*p(0,0,9),w,.22,18,cream,phi)
        B(*p(0,.138,16),w,.24,4.2,brick,phi)
        for z,h,d,c in ((1.2,2.4,.42,stone[1]),(13.91,.25,.43,stone[4]),(18.1,.42,.55,stone[3])):
            B(*p(0,.11,z),w,d,h,c,phi)
        for i in range(n):
            pos=(i+.5-n/2)*w/n*(.79 if n==6 else 1.)
            for z,h in ((3.3,2.55),(8.83,3),(14.6,1.98)):
                if n==6 and z==3.3:continue
                arch(*p(pos,.29,z),1.53,h,phi,navy)
                arch(*p(pos,.31,z+.1),1.32,h-.23,phi,rng.choice(panes))
                B(*p(pos,.33,z+h*.47),.076,.05,h*.87,navy,phi)
                B(*p(pos,.33,z+h*.71),1.36,.05,.083,navy,phi)
                B(*p(pos,.35,z-.08),1.77,.27,.15,stone[2],phi)
        for i in range(n*3):
            B(*p((i+.5-1.5*n)*w/(3*n),.32,17.54),.31,.45,.72,'#C9B38D',phi)
            if not low:
                B(*p((i+.5-1.5*n)*w/(3*n),.31,17.22),.43,.57,.16,'#AB865D',phi)
    for s in signs:
        x=22*s
        B(x,2,9,13.8,28,18,cream)
        wing(x,-12,0,6,14)
        wing(29*s,2,s*pi/2,10,28)
        wing(15*s,2,-s*pi/2,10,28)
        # Sammanhängande sadeltak med valmad gavel vid torget.
        face([(x-7.4,-12.3,18.22),(x+7.4,-12.3,18.22),(x,-8.5,21.3)],cap)
        face([(x,-8.5,21.3),(x+7.4,-12.3,18.22),(x+7.4,16,18.22),(x,16,21.3)],cap)
        face([(x-7.4,-12.3,18.22),(x,-8.5,21.3),(x,16,21.3),(x-7.4,16,18.22)],cap)
        B(x,5,21.28,1.09,2.72,1.77,brick)
        B(x,5,22.17,1.26,2.94,.18,cap)
    # Halvcirkel mot vallgraven.
    for i in range(24):
        a,b=pi/2+i*pi/24,pi/2+(i+1)*pi/24
        def P(t,r,z):return ring(0,16,r,z,t)
        for rad,phi in ((29,(a+b)/2),(15,(a+b)/2+pi)):
            x,y,_=P((a+b)/2,rad*cos(pi/48),0)
            wing(x,y,phi,1,2*rad*sin(pi/48)+.018)
        for r,z,R,h,c in ((29.4,18.22,22,21.3,cap),(22,21.3,14.61,18.22,cap),(15,.02,29,.02,stone[0])):
            face([P(a,r,z),P(b,r,z),P(b,R,h),P(a,R,h)],c)
    # Ny del mot torget med rundade glasfasader och indragen takvåning.
    # Mindre skiftning mellan glasen. Närmaste golv visar varmare reflexer.
    original_panes=panes
    panes=['#647B88','#A3A392','#7B919A','#6F8590','#9A9F93','#69828D']
    for radius,z,h in ((11.5,1.79,12.25),(8.85,14.26,2.38)):
        B(0,1.5,z+h/2,radius*2,36,h,navy)
        for s in signs:
            for i in range(14):
                y=-16.5+(i+.5)*36/14
                B(s*(radius+.05),y,z+h/2,.095,2.48,h,rng.choice(panes))
                B(s*(radius+.16),y-1.28,z+h/2,.12,.105,h,cap)
        for j in range(18):
            a=(j-9)*pi/18
            b=a+pi/18
            for i in range(3 if h>4 else 1):
                u=z+i*h/3
                v=u+h/3 if h>4 else z+h
                face([ring(0,-16.5,radius,u,a),ring(0,-16.5,radius,u,b),ring(0,-16.5,radius,v,b),ring(0,-16.5,radius,v,a)],rng.choice(panes))
                beam(ring(0,-16.5,radius,u,a),ring(0,-16.5,radius,u,b),.096,.09,navy)
            B(*ring(0,-16.5,radius,z+h/2,a),.118,.14,h,navy,a)
        B(0,1.5,z+h+.066,2*radius+.68,36.64,.25,cap)
        cyl("Glasrotund",(0,-16.5,z+h+.068),radius+.32,.26,cap,n=32)
    B(0,-6,.94,28,46,1.88,stone[1])
    for i in range(11):
        B(0,-29.22-i*.424,1.79-i*.17,28+i*.5,.436,.18,stone[i%2])
    for s in signs:
        beam((s*13.4,-29,2.71),(s*13.4,-33.5,1),.093,.082,navy)
        for i in range(6):
            B(13.4*s,-29-i*.88,2.28-i*.34,.068,.068,.95,navy)
    B(0,-28.15,3.54,7.99,.64,3.29,navy)
    for i in range(5):
        B(-3.1+i*1.55,-28.5,3.48,1.42,.09,3.1,panes[1])
    B(0,-28,5.25,10,3.52,.23,cap)

    # Historiska hörnpilastrar, rusticerad sockel och takavvattning.
    for s in signs:
        for edge in (-1,1):
            x=s*22+edge*6.66
            B(x,-12.34,9.13,.53,.42,18.16,brick)
            B(x,-12.45,17.92,.85,.63,.55,stone[3])
            for i in range(6):
                B(x,-12.61,.28+.46*i,.72,.26,.42,stone[i])
            cyl("Stuprör",(x-edge*.46,-12.53,9.11),.093,18.21,cap,n=8)
        B(s*29.31,2,18.14,.24,28.31,.25,cap)
        B(s*29.2,2,7.23,.32,28.18,.21,brick)
        for k in range(7):
            x=s*25.71
            y=-7.19+3.26*k
            box("Takfönster",(x,y,19.86),(2.14,1.7,.186),navy,rot=(0,s*.394,0))
            box("Glas",(x,y,19.97),(1.85,1.42,.095),panes[1],rot=(0,s*.394,0))
    # Entresolens stålband följer rotundans böjning.
    for j in range(18):
        a=(j-9)*pi/18
        b=a+pi/18
        for z in (5.88,9.98,13.97):
            beam(ring(0,-16.5,11.62,z,a),ring(0,-16.5,11.62,z,b),.21,.22,cap)
        for s in signs:
            B(s*11.65,-15.58+1.75*j,8.22,.13,.115,11.73,cap)
    for z in (5.88,9.98,13.97):
        for s in signs:
            B(s*11.69,1.47,z,.36,35.88,.21,cap)
    # Universitetsentré med skylt, skärmtak, handledare och gångljus.
    B(0,-29.74,5.29,10.1,.23,1.22,navy)
    label("PEDAGOGEN  A",(0,-29.89,5.3),.95,"#F7EEDB")
    for k in range(6):
        B(-4.3+k*1.72,-28.31,5.06,.115,2.76,.18,stone[1])
    for s in signs:
        for x in (5.74,6.02):
            beam((s*x,-29.12,2.84),(s*x,-33.54,1.09),.068,.064,cap)
            for i in range(3):
                B(s*x,-29.2-i*2.08,2.26-.84*i,.062,.063,1.07,cap)
        for y in (-27.4,-23.25):
            B(12.54*s,y,2.27,.34,.34,.99,cap)
            B(12.54*s,y,2.68,.37,.37,.146,"#F7DEAD")

    # Trappans sidostöd och låg granitmur vid entréterrassen.
    for side in signs:
        for i in range(11):
            B((14.31+i*.25)*side,-29.22-i*.424,2.06-i*.17,.65,.445,.69,stone[i%4])
        B(13.71*side,-20.47,1.16,.52,16.9,2.31,stone[1])
        B(13.71*side,-20.47,2.37,.66,16.9,.186,stone[3])
        B(8.43*side,-28.43,2.33,4.26,.66,.92,stone[1])
    for i in range(6):
        B(-3.87+i*1.548,-28.61,3.55,.09,.116,3.34,'#A9A9A3')
    for i in range(10):
        B(-4.36+i*.97,-29.11,5.07,.72,.126,.092,'#FFDB91')
    for i in range(16):
        B(0,-11.21+i*1.83,16.84,16.75,.081,.099,cap)
    # Glasad förbindelse till biblioteket i den äldre halvcirkeln.
    B(0,25.39,6.91,17.47,12.13,10.12,navy)
    for k in range(8):
        B(-7.71+2.2*k,25.39,12.1,2.15,12.07,.23,'#68818D')
    panes=original_panes
    start("Kuggen")
    # En fast palett
    # ger samma placering i detaljmodellen och i avståndsmodellen.
    rng=Random(2011)
    palette=['#BF262F','#C62D45','#903143','#DD3827','#8E172C','#B04C56','#AA3342','#E46731','#ED7829','#94A557','#677C39','#F4A8A4','#B9675B']
    panes=["#344D5B","#436269","#405B65","#3A5560","#4F6A70","#435966"]
    # Kuggformade fasadelement med diagonalt skurna glas.
    for j in range(5):
        n=34+j*2
        radius=12.1+j*.74
        cx=.19*j
        z=3.78*j
        top=z+3.78
        cyl("Bjälklag",(cx,0,z+.061),radius,.122,navy,n=32)
        for i in range(n):
            a=(i-.5)*tau/n
            b=a+tau/n
            def k(u,r,h):return ring(cx,0,radius+r,h,a+(b-a)*u)
            color=rng.choice(palette[:6] if rng.random()<.12 else palette)
            contrasting=rng.choice(palette[:7] if rng.random()<.32 else palette)
            head=top-(1.22 if j==4 else .128)
            visible=contrasting if j else color
            protrusion=.893 if j else .02
            def e(u,h):return k(u,protrusion*u,h)
            face([e(0,z),e(.35,z),e(.35,top),e(0,top)],color)
            face([e(.35,z),e(1,z),e(1,z+.13),e(.35,z+.13)],color)
            face([e(.35,head),e(1,head),e(1,top),e(.35,top)],color)
            if j:
                face([e(.35,z+.13),e(1,z+.13),e(.35,head)],visible)
                beam(e(.35,head),e(1,head),.088,.068,navy)
                beam(e(1,head),e(1,z+.13),.082,.071,navy)
                face([e(1,z+.13),e(1,head),e(.35,head)],rng.choice(panes))
                beam(e(1,z+.13),e(.35,head),.067,.064,navy)
            else:
                face([e(.35,z+.13),e(1,z+.13),e(1,head),e(.35,head)],rng.choice(panes))
            face([e(1,z),k(1,0,z),k(1,0,top),e(1,top)],'#842128')
            face([k(0,-.3,z),k(1,-.3,z),e(1,z),e(0,z)],navy)
            face([e(0,top),e(1,top),k(1,-.3,top),k(0,-.3,top)],color)
            for s in range(1,6):
                h=z+s*.63
                edge=.35+.64*max(0,(head-h)/(head-z-.13)) if j else .35
                def line(u):
                    a,b=Vector(e(0,h)),Vector(e(1,h))
                    return a.lerp(b,u)+Vector((sin((i+.1)*tau/n),-cos((i+.1)*tau/n),0))*.017
                if not globals().get('low'):
                        startline=Vector(e(0,h))+Vector((sin(a),-cos(a),0))*.037
                        endline=Vector(e(.35,h))+Vector((sin(a),-cos(a),0))*.037
                        beam(startline,endline,.027,.037,'#58222B')
                        if edge>.36:beam(endline,line(edge),.025,.029,'#59252B')
                if j:
                    beam(e(0,z),e(0,top),.051,.055,'#622435')
                    beam(e(.35,z),e(.35,top),.04,.04,'#612235')
    cyl("Tak",(.76,0,18.92),15.08,.14,cap,n=32)
    cyl("Trapphus",(-4,1.74,19.42),3.29,.94,stone[1],n=24)
    cyl("Plåttak",(-4,1.74,19.92),3.39,.14,navy,n=24)
    for j in range(3):
        for i in range(54):
            a=i*tau/54
            beam(ring(.76,0,16.3,15.46+j*1.55,a),ring(.76,0,16.3,15.46+j*1.55,a+tau/54),.064,.065,navy)
    for i in range(18):
        t=tau*i/18
        beam(ring(.76,0,15,18.66,t),ring(.76,0,16.3,18.56,t),.088,.089,navy)
        B(*ring(.76,0,16.3,17.02,t),.063,.073,3.11,navy,t)
    # Mobile brise-soleil pictured on the side opposite the Chalmers wall.
    # Diagonal strips and visible openings, in place of opaque checks.
    for i in range(76 if not low else 43):
        lo=pi-.58+1.23*i/(76 if not low else 43)
        step=1.23/(76 if not low else 43)
        for j in range(5 if not low else 2):
            h=3.78/(5 if not low else 2)
            a=lo-j*h*.008;b=a-h*.008
            z=15.15+j*h
            def shade(t,z):return ring(.76,0,16.49,z,t)
            face([shade(a,z),shade(a+step*.67,z),shade(b+step*.67,z+h),shade(b,z+h)],rng.choice(['#982736','#993021','#752929','#B33D24','#8C3941','#701B1B','#8B7045']))
    # Glazed entrance and concrete campus wayfinding wall. Opposite service bay.
    for i in range(-4,5):
        a,b=i*.102,(i+1)*.102
        def k(t,z):return ring(0,0,12.25,z,t)
        face([k(a,.29),k(b,.29),k(b,3.54),k(a,3.54)],rng.choice(panes))
        for z in [.26,2.77,3.56]:beam(k(a,z),k(b,z),.083,.076,navy)
        beam(k(a,.22),k(a,3.56),.067,.088,navy)
    for i in range(4):
        B(-1.88,-13.48+i*.265,.045+i*.088,5.08,.291,.09,'#928D82')
    for s in [-1,1]:
        B(-1.89+s*.16,-12.43,1.43,.052,.09,.63,'#C9CDC9')
    B(3.84,-13.72,.754,8.94,.566,1.508,'#C6BDA9')
    for h in [.37,.76,1.13]:B(3.84,-14.01,h,8.93,.032,.029,'#918574')
    B(3.84,-14.025,.987,7.44,.058,.64,'#C6BDA9')
    label("CHALMERS",(3.84,-14.076,.97),.69,"#393636")
    for i in range(8):
        a=pi-.32+i*.08;b=a+.08
        def red(u,h):return ring(0,0,12.24,h,u)
        face([red(a,.145),red(b,.145),red(b,3.48),red(a,3.48)],'#A92329')
        for z in [.57,1.12,1.69,2.21,2.84,3.43]:beam(red(a,z),red(b,z),.036,.053,'#68262A')
        beam(red(a,.13),red(a,3.53),.046,.05,'#672029')

    # Glaspartierna ligger i indragna nischer. Skärmens över- och underkant
    # vilar på de två cirkulära skenorna runt översta våningen.
    for k in range(34):
        a=(k-.5)*tau/34
        b=a+tau/34
        z=3.55
        beam(ring(0,0,12.15,z,a),ring(0,0,12.15,z,b),.132,.193,navy)
        if abs(a)>.28 and a<tau-.31:
            B(*ring(0,0,12.12,1.79,a),.098,.091,3.54,navy,a)
    for j in range(18):
        a=pi-.62+j*1.262/18
        b=a+1.262/18
        for z in (15.11,18.96):
            beam(ring(.76,0,16.42,z,a),ring(.76,0,16.42,z,b),.088,.14,"#6F3038")
        if not j%3:
            B(*ring(.76,0,16.46,17.03,a),.11,.118,3.82,navy,a)
    # Fristående gångbrodelar möter var sitt angränsande hus i originalet.
    # De är kapade tvärs över sina glaspartier vid tomtgränsen.
    for sign in (-1,1):
        angle=.114 if sign>0 else -.045
        def pos(u,v,h):return sign*u*cos(angle)-v*sin(angle),sign*u*sin(angle)+v*cos(angle),h
        def piece(u,v,h,w,d,H,c):
            B(*pos(u,v,h),w,d,H,c,angle)
        length=16.7 if sign==1 else 11.6
        startX=12.19
        centerX=startX+length/2
        for z in (3.99,7.19):piece(centerX,0,z,length,3.54,.21,navy)
        piece(centerX,0,5.58,length,3.31,3.06,'#2C393C')
        for side in (-1,1):
            count=14 if sign==1 else 10
            for i in range(count):
                dx=length/count
                piece(startX+dx*i,side*1.758,5.58,.077,.111,3.06,navy)
                for j in range(11):
                    col=rng.choice(palette[:7] if rng.random()<.5 else palette) if (j%2==0 and rng.random()<.92) else rng.choice(['#446072','#92AFB6','#4A6577','#607E8B'])
                    piece(startX+dx*(i+.5),side*1.72,4.26+j*.268,dx-.069,.1,.208,col)
    for k in range(32):
        a,b=k*tau/32,(k+1)*tau/32
        beam(ring(.76,0,14.95,19.07,a),ring(.76,0,14.95,19.07,b),.156,.22,'#974035')
    for j in range(6):
        B(5.11,j*2.03-6.1,19.09,4.31,1.66,.25,navy)
        for k in range(9):B(3.21+k*.47,j*2.03-6.1,19.23,.25,1.54,.081,'#777C78')
    for k in range(4):
        B(-2.44+k*.4,-12.33,1.48,.06,.076,2.39,navy)


goteborg_river()

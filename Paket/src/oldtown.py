# Procedural exteriors. Local X runs along a facade, local -Y points out.
def oldtown():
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

    lime='#DCD1B8'
    white='#EEE6D6'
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
        panel(F,'Valv',color,outline,y,.086)
        trace('Omfattning',edge,[F(u,y-.089,v) for u,v in outline[1:]+outline[:2]],min(.16,w*.094),4)
        for k in range(1,bars+1):
            t=2*k/(bars+1)-1
            r=profile(t)
            rect(F,'Spröjs',edge,x+t*w,y-.114,(z+r)/2,.077,.081,r-z)
        if bars:
            for k in [1,2,3]:
                rect(F,'Tvärpost',edge,x,y-.119,z+(h-z)*k/3,w*2,.087,.089)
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
    slate='#576067'
    roof='#9F5034'
    dark='#2E343A'
    granite='#90857B'
    stone=['#837973','#ACA093','#77695C','#877C70','#A49A8F']
    def hip(w,d,z,h,c,cut=.04):
        lower=[(-w,-d,z),(w-cut,-d,z),(w,-d+cut,z),(w,d,z),(-w,d,z)]
        upper=[(min(0,d-w),-.052,h),(max(0,w-d)-.024,-.052,h),(max(0,w-d),-.024,h),(max(0,w-d),.052,h),(min(0,d-w),.052,h)]
        if w==d: raise ValueError('Hipped roof needs a ridge')
        # Force each roof plane to triangulate consistently.
        for j in range(5):
            k=(j+1)%5
            add('Tegelpannor',c,[lower[j],lower[k],upper[k],upper[j]],[(0,1,2),(0,2,3)])
            # Each crest rises perpendicular to the corresponding eave. Shorten it
            # where its ray meets the hip or the ridge.
            P,Q=Vector(lower[j]),Vector(lower[k])
            A,B=Vector(upper[j]),Vector(upper[k])
            R=(Q-P).normalized()
            span=(Q-P).length
            n=round(span/.243)
            if n>1:
                for ridge in range(n):
                    offset=span*(ridge+.5)/n
                    foot=P+R*offset
                    a=(A-P).dot(R)
                    b=(B-P).dot(R)
                    if offset<a and a>.005:
                        end=P.lerp(A,offset/a)
                    elif offset>b and span-b>.005:
                        end=Q.lerp(B,(span-offset)/(span-b))
                    else:
                        end=A.lerp(B,max(0,min(1,(offset-a)/max(.01,b-a))))
                    if (end-foot).length>.06:
                        tile=rand.choice(['#AE5736','#A8583E','#924A32','#BA6544','#A15033'])
                        line('Tegelpanna',tile,foot,end,.064,6)
            line('Nock',trim,lower[j],upper[j],.065)
            line('Ränna',dark,lower[j],lower[k],.088,6)
        line('Nockpannor',c,upper[0],upper[1],.107,8)
        for i in range(1,18):
            def lerp(a,b):
                return tuple(p+(q-p)*i/18 for p,q in zip(a,b))
            pts=[lerp(a,b) for a,b in zip(lower,upper)]
            trace('Tegelpanna','#A45638',pts+pts[:1],.043,4)
        add('Takfot',dark,lower,[tuple(reversed(range(5)))])
        add('Taknock',roof,upper,[tuple(range(5))])
    def chimney(x,y,z,c):
        rect(W,'Skorsten',c,x,y,z-.89,.91,.86,2.4)
        rect(W,'Krona',slate,x,y,z+.33,1.08,1.04,.17)
        line('Kanal',dark,(x,y,z+.33),(x,y,z+.76),.123,8)
    start('Drottning Kristinas jaktslott')
    ochre='#D3A054'
    w,d=6.9,5.32
    base=[(-w,-d),(w-2.6,-d),(w,-d+2.6),(w,d),(-w,d)]
    def floorlayer(c,z,t):
        shell('Stenfot' if z==0 else 'Kalkfasad',c,[(x,y,t) for x,y in base],[(x,y,z) for x,y in base])
    floorlayer(granite,0,1.5)
    floorlayer(ochre,1.5,4.99)
    hip(w+.4,d+.4,4.98,8.35,'#9D5938',2.84)
    chimney(0,.09,9.21,dark)
    for i,((x,y),(X,Y)) in enumerate(zip(base,base[1:]+base[:1])):
        F=frame(atan2(Y-y,X-x),(x+X)/2,(y+Y)/2)
        width=hypot(X-x,Y-y)
        n=round(width/.474)
        for k in range(5):
            for j in range(n+(k%2)):
                a=-width/2+max(0,j-.5*(k%2))*width/n
                b=min(width/2,a+width/n) if k%2==0 or j else a+width/n*.5
                u=(a+b)/2
                r,h=(b-a)*.49,rand.uniform(.136,.161)
                shape=[(u+r*cos(t*pi/4+.21),.159+.299*k+h*sin(t*pi/4+.21)) for t in range(8)]
                c,thick=rand.choice(stone),rand.uniform(.087,.174)
                if globals().get('low',False):
                    add('Natursten',c,[F(x,-.032,z) for x,z in shape],[tuple(range(8))])
                else:
                    panel(F,'Natursten',c,shape,-.026,thick)
        for k in range([2,1,2,3,3][i]):
            u=(k+.5)*width/[2,1,2,3,3][i]-width/2
            if i==3 and k==1:
                rect(F,'Portträ',dark,u,-.123,2.338,2.82,.262,3.737)
                for j in range(4):
                    rect(F,'Trappsteg',granite,u,-.81+.17*j,.082+j*.147,3.022,.35,.163)
            else:
                rect(F,'Fönsterkarm','#666868',u,-.091,3.531,1.816,.214,1.647)
                for side in [-1,1]:
                    rect(F,'Gråmålat trä','#9A9990',u+side*.411,-.216,3.544,.775,.124,1.461)
                    for h in [3.218,3.853]:
                        rect(F,'Fönsterglas','#414B51',u+side*.411,-.284,h,.634,.067,.566)
                rect(F,'Bleck',slate,u,-.235,2.701,1.957,.39,.118)
                panel(F,'Slutsten',slate,[(u-.09,4.323),(u+.09,4.323),(u+.164,4.498),(u-.164,4.498)],-.136,.151)
        if i!=1:
            trace('Stuprör',dark,[F(-width/2+.24,-.31,.14),F(-width/2+.24,-.117,.43),F(-width/2+.24,-.117,4.73),F(-width/2+.24,-.41,4.98)],.072,6)
        for dx in [-width/2+.198,width/2-.198]:
            rect(F,'Hörnlist','#BB7D3F',dx,-.083,3.187,.154,.142,3.321)
        if i in (0,1):
            u=width*.426
            height=4.106 if i==0 else 4.141
            rect(F,'Gatuskylt','#244779',u,-.154,height,.614,.039,.249)
            for s in [-1,1]:
                rect(F,'Emaljkant',white,u,-.181,height+s*.109,.585,.035,.017)
    G=frame(pi,0,d)
    # Double courtyard door and the glazed roof strip that interrupts the tiles
    grey='#838689'
    rect(G,'Karm',grey,0,-.214,4.506,3.171,.34,.766)
    for k in range(-9,10):
        rect(G,'Trälist',slate,k*.154,-.404,4.5,.044,.067,.68)
    for sign in [-1,1]:
        u=sign*.644
        rect(G,'Trädörr',grey,u,-.339,2.366,1.24,.144,3.607)
        for h in [1.46,2.442,3.448]:
            H=.32 if h==2.442 else 1.231
            rect(G,'Spår',slate,u,-.414,h,1.041,.051,H)
            rect(G,'Träfyllning','#93999B',u,-.457,h,.929,.071,H-.123)
        rect(G,'Mässing','#A6834D',u,-.516,3.383,.756,.066,.312)
        rect(G,'Karm',slate,sign*1.418,-.247,2.454,.236,.332,3.962)
        rect(G,'Lyktglas','#DFDAC3',sign*1.818,-.361,3.613,.233,.324,.341)
        for h in [3.401,3.809]:
            rect(G,'Lyktplåt',dark,sign*1.818,-.332,h,.314,.371,.078)
        line('Stuprör',dark,G(sign*1.663,-.287,.081),G(sign*1.663,-.287,4.876),.071)
    disk(G,'Trycke',dark,.174,-.527,2.173,.094,.133,10)
    for j in range(3):
        x=j-1
        panel(frame(-pi/2,-x,5.32),'Takglas',[ '#657C89','#82929C','#738994'][j],[(-.36,5.053),(3.759,7.503),(3.759,7.619),(-.36,5.168)],0,.982)
    for x in [-1.5,-.5,.5,1.5]:
        line('Plåtfals',dark,G(x,-.369,5.182),G(x,3.768,7.631),.069)
    for y in [-.81,1.66]:
        F=frame(pi/2,5.61,y)
        panel(frame(pi,5.61,y),'Takkupa',dark,[(0,5.98),(2.14,7.042),(2.14,7.116),(0,7.116)],0,1.39)
        rect(F,'Karm',slate,0,0,6.525,1.313,.147,1.028)
        rect(F,'Glas',glass,0,-.097,6.51,1.08,.073,.828)
        rect(F,'Mittpost',white,0,-.148,6.51,.055,.048,.848)
        rect(F,'Bleck',dark,0,-.17,6.071,1.249,.134,.112)
        rect(F,'Kupans tak',slate,0,1.08,7.15,1.57,2.47,.15)
    for x in [-3.61,3.61]:
        rect(G,'Takkupa',dark,x,1.802,6.411,1.459,1.688,1.076)
        rect(G,'Karm',grey,x,.923,6.456,1.072,.141,.954)
        for s in [-1,1]:
            rect(G,'Glas',glass,x+s*.234,.839,6.456,.41,.057,.824)
        rect(G,'Takplåt',slate,x,1.976,7.018,1.677,2.181,.175)
    flush()

    start('Gathenhielmska huset')
    grey='#B0B3AB'
    white='#CDCBC4'
    lime='#777E7E'
    rect(W,'Sockel',slate,0,0,.49,29.24,14.18,.98)
    rect(W,'Trähus',grey,0,0,5.41,29,14,8.92)
    hip(14.98,7.47,9.85,16.366,roof)
    for s in [-1,1]:
        chimney(s*7.42,.16,17.177,granite)
    for k in range(4):
        d=7 if k%2==0 else 14.5
        a=k*pi/2
        n=9 if k%2==0 else 4
        F=frame(a,d*sin(a),-d*cos(a))
        pitch=(29 if n==9 else 14)/n
        for i in range(n+1):
            u=(i-n/2)*pitch
            rect(F,'Pilaster',white,u,-.123,5.36,.63,.36,8.87)
            for z in [1.19,9.39]:
                rect(F,'List',lime,u,-.164,z,.787,.452,.34)
        for i in range(n):
            x=(i+.5-n/2)*pitch
            if x==0:
                rect(F,'Entré','#53636C',0,-.093,2.512,1.99,.23,3.29)
                rect(F,'Överljus',dark,0,-.244,3.878,1.82,.183,.517)
                for u in [-.773,-.338,.338,.773]:
                    line('Solstråle',lime,F(0,-.376,3.657),F(u,-.376,4.115),.044)
                rect(F,'Trälist',white,0,-.316,3.586,2.152,.18,.108)
                for s in [-1,1]:
                    for z in [1.78,2.99]:
                        rect(F,'Spegeldörr','#6C7B80',s*.463,-.242,z,.766,.09,1.06)
                    rect(F,'Handtag','#C59957',s*.071,-.317,2.44,.062,.083,.32)
                disk(F,'Vapen',white,0,-.186,5.31,.572,.29,8)
                disk(F,'Relief',granite,0,-.364,5.31,.41,.122,8)
                for j in range(6):
                    rect(F,'Trappsteg',granite,0,-1.991+.338*j,.084+.147*j,5.67-j*.547,.377,.166)
            else:sash(F,x,3.17,1.61,2.26)
            sash(F,x,7.49,1.61,2.24)
            rect(F,'Kornisch','#8B908A',x,-.195,4.59,2.13,.37,.222)
            rect(F,'Fönsteröverstycke',lime,x,-.183,8.678,1.872,.296,.206)
            for h in ([7.712] if x==0 else [3.486,7.712]):
                rect(F,'Tvärpost',slate,x,-.289,h,1.71,.078,.107)
                rect(F,'Mittpost',slate,x,-.273,h-.25,.114,.072,2.27)
        rect(F,'Gesims',lime,0,-.147,9.72,n*pitch+.451,.541,.287)
        # Timber panelling and separate jambs on the street and garden facades
        for j in range(1,round(n*pitch/.39)):
            u=-n*pitch/2+j*.39
            rect(F,'Fasadbräda','#8F948F',u,-.008,5.32,.022,.035,8.52)
        if n==9:
            for side in [-1,1]:
                for j in range(29):
                    u=side*(4.42+j*.321)
                    line('Räckesståndare',dark,F(u,-.698,.06),F(u,-.698,1.362),.034)
                for z in [.526,1.278]:
                    line('Överliggare',dark,F(side*4.42,-.698,z),F(side*13.421,-.698,z),.052)
                rect(F,'Stenmur',granite,side*8.92,-.532,.223,9.157,.647,.446)
                for j in range(5):
                    a=.77+j*.364
                    line('Bladverk',white,F(side*.135,-.449,5.163+j*.13),F(side*.59*sin(a),-.449,5.123+j*.157),.063)
            trace('Vapensköld','#776F5A',[F(u,-.45,z) for u,z in [(-.288,5.534),(.288,5.534),(.252,5.222),(0,5.018),(-.252,5.222),(-.288,5.534)]],.044)
    flush()

    start('Domkyrkobrunnen')
    limestone='#A19888'
    bronze='#426358'
    rect(W,'Stenhus',limestone,0,0,2.57,2.76,2.76,5.14)
    for z,w,h,c in [(.435,3.032,.87,granite),(3.612,2.952,.217,granite),(3.89,3.09,.24,limestone),(4.075,3.17,.102,bronze),(5.24,3.51,.246,granite),(5.43,3.67,.117,bronze)]:
        rect(W,'Gesims',c,0,0,z,w,w,h)
    # Two short raised parapets replace the over-wide top tier.
    for sign in [-1,1]:
        rect(W,'Parapet',limestone,0,1.517*sign,5.663,2.212,.262,.376)
        rect(W,'Kopparplåt',bronze,0,1.517*sign,5.878,2.31,.375,.069)
        rect(W,'Stenfog',stone[2],.611*sign,-1.517,.429,.027,.039,.858)
    rect(W,'Stenfog',stone[3],0,-1.518,.429,.026,.057,.856)
    for i in range(4):
        F=frame(i*pi/2)
        for s in [-1,1]:
            for j in range(8):
                rect(F,'Hörnkedja',limestone,s*1.14,-1.206,1.053+j*.332,.565,.596,.316)
            disk(F,'Rosett',granite,s*1.017,-1.395,4.727,.164,.083)
            disk(F,'Rosett',limestone,s*1.017,-1.459,4.727,.099,.079)
        for j in range(-5,6):
            rect(F,'Tandsnitt',limestone,j*.267,-1.45,5.064,.142,.255,.137)
        arch(F,0,.69,4.15,4.19,4.83,limestone,granite,False,0,-1.432)
        if i%2:
            for z in [1.184,2.172,3.162]:
                rect(F,'Stenhäll','#948B7C',0,-1.391,z,1.711,.083,.961)
            continue
        rect(F,'Stentavla','#998B75',0,-1.421,2.91,1.674,.13,.946)
        disk(F,'Medaljong',bronze,0,-1.463,1.58,.248,.18)
        sphere('Drakhuvud',F(0,-1.625,1.564),(.18,.212,.181),bronze)
        for s in [-1,1]:
            sphere('Öga',F(s*.112,-1.786,1.606),(.043,.047,.048),dark)
            line('Horn',bronze,F(s*.094,-1.65,1.641),F(s*.21,-1.63,1.856),.051)
        trace('Tapp',bronze,[F(0,-1.735,1.53),F(0,-1.934,1.448),F(0,-1.971,1.381)],.059,8)
        sphere('Kar',F(0,-1.553,.908),(.478,.472,.214),bronze)
        diskTop=F(0,-1.553,1.041)
        line('Vattenspegel','#527987',diskTop,F(0,-1.553,1.093),.366,20)
        ring=[F(.399*cos(j*pi/10),-1.553+.399*sin(j*pi/10),1.064) for j in range(21)]
        trace('Kant',bronze,ring,.057)
        for s in [-1,1]:
            # Brow, ridged muzzle and raised frame of the tablet
            trace('Ögonbryn','#2F514A',[F(s*.166,-1.784,1.697),F(s*.09,-1.817,1.643),F(0,-1.813,1.661)],.022)
            for j in range(4):
                line('Drakman',bronze,F(s*.021,-1.531,1.673+.048*j),F(s*(.29-.041*j),-1.583,1.469+.078*j),.051,5)
            trace('Vinge',bronze,[F(s*.081,-1.558,1.519),F(s*.337,-1.493,1.581),F(s*.246,-1.461,1.856),F(s*.139,-1.542,1.69)],.053,5)
            line('Öron',bronze,F(s*.117,-1.64,1.691),F(s*.149,-1.653,1.894),.041)
        for z in [1.474,1.531,1.597]:
            rect(F,'Fjäll',bronze,0,-1.829,z,.141,.064,.043)
        for j in range(9):
            a=pi*(j+.5)/9
            line('Kannelering',bronze,F(.281*cos(a),-1.553-.282*sin(a),.793),F(.428*cos(a),-1.553-.427*sin(a),1.042),.028,4)
        sphere('Överkäke',F(0,-1.817,1.568),(.102,.243,.094),bronze)
        sphere('Underkäke',F(0,-1.82,1.479),(.092,.216,.047),bronze)
        for k in range(3):
            disk(F,'Patina','#736E5D',.017*k,-1.518,.812-.211*k,.114-k*.027,.031,12)
        line('Pipring','#31544B',F(0,-1.968,1.392),F(0,-1.98,1.351),.079,10)
    flush()

    start('Stora Saluhallen')
    zinc='#9FAFB4'
    edge='#758997'
    buff='#BE8D58'
    cocoa='#674638'
    sepia='#9C7659'
    wine='#923442'
    shellglass='#455963'
    # Central iron nave with one south projection and a low east extension.
    L,B=33.0,13.16
    pitch=2*L/13
    rect(W,'Saluhall',buff,0,0,2.7,L*2-2.67,2*B,5.4)
    rect(W,'Saluhall',buff,0,0,2.714,L*2,2*B-2.71,5.372)
    rect(W,'Sockel',granite,0,0,.255,L*2-2.62,B*2+.09,.51)
    rect(W,'Sockel',granite,0,0,.257,L*2+.08,B*2-2.66,.514)
    for sx in [-1,1]:
        for sy in [-1,1]:
            x,y=sx*(L-1.355),sy*(B-1.355)
            for z,h,r,c in [(0,5.26,1.355,buff),(0,.48,1.404,granite),(4.663,.452,1.412,lime),(5.093,.261,1.48,zinc)]:
                line('Rundat tegelhörn',c,(x,y,z),(x,y,z+h),r,20)
            for z in [1.035,2.216,3.396,4.553]:
                line('Mönstertegel',cocoa,(x,y,z-.128),(x,y,z+.124),1.396,20)
    def roofcap(x,y,z,u,v,h):
        def ring(w,d,Z):
            return [(x+X,y+Y,Z) for X,Y in [(-w,-d),(w,-d),(w,d),(-w,d)]]
        shell('Takplåt',zinc,ring(u*.58,v*.62,z+h),ring(u,v,z))
    def vault(F,w,d,z,r,bays,main):
        def arc(j,e=0):
            return ((w+e)*cos(j*pi/24),z+(r+e)*sin(j*pi/24))
        panel(F,'Valvtak plåt',zinc,[arc(j) for j in range(25)],0,2*d)
        for k in range(bays+1):
            t=d*(2*k/bays-1)
            trace('Ståndfals',edge,[F(x,t,h) for x,h in [arc(j,.02) for j in range(25)]],.039,3)
            if main and k<bays:
                for j in [5,6,7,8]:
                    a,h=arc(j,.025)
                    b,H=arc(j+1,.025)
                    add('Glasfält',shellglass,[F(a,t+.049,h),F(a,t+2*d/bays-.049,h),F(b,t+2*d/bays-.049,H),F(b,t+.049,H)],[(0,1,2,3)])
        for y in ([-d,d] if main else [-d]):
            s=1 if y>0 else -1
            panel(F,'Gavelglas',shellglass,[arc(j,-.107) for j in range(25)],y+s*.066,.169)
            for a,radius,rad in [(.219,.238,.068),(.457,.131,-.281),(.486,.056,-.46)]:
                trace('Järnbåge',zinc,[F(x,y+s*a,h) for x,h in [arc(j,rad) for j in range(25)]],radius,6)
            for k in range(-7,8):
                x=k*w/8
                h=r*sqrt(1-(x/w)**2)
                rect(F,'Fönsterpost',edge,x,y+s*.196,z+h/2,.132 if k%3==0 else .058,.116,h)
            for k in range(1,5):
                rect(F,'Spröjs',edge,0,y+s*.2,z+r*k/5,2*w*sqrt(1-(k/5)**2),.107,.097)
            if main:
                t=y-s*1.14
                rect(F,'Ventilhuv',zinc,0,t,z+r+.355,3.939,3.641,1.371)
                for k in range(-4,5):
                    rect(F,'Ventilgaller',edge,k*.391,t+s*1.835,z+r+.562,.183,.092,.725)
                rect(F,'List',edge,0,t,z+r+1.092,4.144,3.846,.145)
                X,Y,_=F(0,t,0)
                roofcap(X,Y,z+r+1.162,1.953,2.075,.889)
                rect(F,'Ventilhuv',zinc,0,t,z+r+2.106,2.63,2.429,.228)
        if main:
            rect(F,'Taknock',edge,0,0,z+r+.101,1.379,d*2+.22,.319)
        else:
            rect(F,'Taknock',zinc,0,-1.62,z+r+.108,1.615,d*2-3.1,.204)
    # Smaller than the perimeter, leaving shop roofs exposed along both sides.
    vault(frame(pi/2,-pitch,0),8.179,23.171,5.393,8.314,50,True)
    vault(frame(0,-pitch,-6.426),5.314,6.767,5.393,5.091,13,False)
    for sx in [-1,1]:
        x=sx*23.171-pitch
        a,b=(x,L-1.324) if sx>0 else (-L+1.324,x)
        w=(b-a)/2
        y=(b+a)/2
        rect(W,'Gavelpåbyggnad',edge,y,0,6.046,2*w,23.09,1.315)
        roofcap(y,0,6.695,w+.15,11.816,1.254)
        for j in range(-8,9):
            rect(W,'Kontorsglas',shellglass,sx*31.701,j*1.329,6.127,.106,1.222,.926)
        for sy in [-1,1]:
            for j in range(3):
                rect(W,'Kontorsglas',shellglass,a+(j+.5)*w*2/3,sy*11.571,6.127,w*.586,.083,.941)
    for m in range(7):
        rect(W,'Källarventil',slate,27.267,-8.664+2.873*m,7.891,.715,.882,.559)
        rect(W,'Kåpa',edge,27.267,-8.664+2.873*m,8.187,.881,1.063,.149)
    for sy in [-1,1]:
        rect(W,'Butikstak plåt',edge,0,sy*10.51,5.413,L*2-2.561,5.14,.085)
        for k in range(25):
            x=-pitch+(k-12)*1.827
            line('Täckplåt',edge,(x,sy*8.0,5.471),(x,sy*12.911,5.471),.045,4)
        for k in [-19,-12,12,19]:
            x=-pitch+k
            rect(W,'Ventil',slate,x,sy*9.622,5.97,.759,.758,1.163)
            rect(W,'Ventilhuv',edge,x,sy*9.622,6.619,.994,.945,.201)
    for i in range(4):
        t=i*pi/2
        d=B if i%2==0 else L
        F=frame(t,d*sin(t),-d*cos(t))
        n=13 if i%2==0 else 5
        w=pitch if i%2==0 else (B*2-2.666)/n
        rect(F,'Fris',lime,0,-.116,5.21,w*n-(2.56 if i%2==0 else 0),.32,.412)
        for k in range(n+1):
            u=(k-n/2)*w
            if i%2==0 and k in [0,n]: u*=.958
            rect(F,'Pelarband',sepia,u,-.163,2.576,.62,.48,5.152)
            for j in [1.01,2.21,3.41,4.61]:
                rect(F,'Rand',cocoa,u,-.197,j,.697,.512,.227)
            disk(F,'Kapitäl',sepia,u,-.184,5.37,.364,.514)
        for k in range(n):
            x=(k-n//2)*w
            if i%2==0 and k in [0,n-1]:x*=.976
            if (i==0 and k==5) or (i%2 and k==n//2):
                arch(F,x,w*.421,.158,2.804,3.93,dark,sepia,False,7,-.241)
                arch(F,x,w*.44,4.193,4.41,6.18,lime,sepia,False,0,-.27)
                if i%2:
                    rect(F,'Tegelram',buff,x,.366,5.673,w*.984,.758,.682)
                for j in range(9):
                    a,b=j*pi/9+.015,(j+1)*pi/9-.015
                    panel(F,'Valvsten',sepia,[(x+dx*cos(theta),4.4+dz*sin(theta)) for dx,dz,theta in [(w*.441,1.78,a),(w*.522,2.24,a),(w*.522,2.24,b),(w*.441,1.78,b)]],-.448,.263)
                for sign in [-1,1]:
                    # Wrought-iron gate, rosettes and hanging lights
                    rect(F,'Grindram',dark,x+sign*.118,-.437,1.713,.103,.086,3.282)
                    trace('Grindkryss',dark,[F(x+sign*.127,-.483,.256),F(x+sign*w*.376,-.483,2.671)],.045,4)
                    for j in range(3):
                        disk(F,'Smidesrosett',sepia,x+sign*(.394+j*w*.122),-.472,2.566,.113,.098,8)
                    u=x+sign*w*.439
                    trace('Lamparm',dark,[F(u,-.452,3.3),F(u,-.833,4.196),F(u,-1.145,4.132)],.041,4)
                    rect(F,'Lykta',white,u,-1.145,4.018,.237,.267,.255)
                    rect(F,'Skärm',dark,u,-1.145,4.177,.422,.452,.091)
                if i==0:
                    disk(F,'Klocka',white,x,-.242,7.23,.709,.168)
                    disk(F,'Urtavla',dark,x,-.335,7.23,.528,.133)
                    for j in range(12):
                        u,v=cos(j*pi/6),sin(j*pi/6)
                        line('Timmar',white,F(x+.39*u,-.443,7.23+.39*v),F(x+.475*u,-.443,7.23+.475*v),.03)
                    trace('Visare',white,[F(x-.24,-.464,7.39),F(x,-.464,7.23),F(x+.13,-.464,7.64)],.031)
            elif i==1 and k!=2:
                for j in range(4):
                    rect(F,'Mönstertegel',cocoa,x,-.146,1.03+j*1.171,w-.28,.346,.286)
                for j in range(-3,4):
                    for row in [1.618,2.798,3.978]:
                        u=x+j*.501
                        panel(F,'Tegel',sepia,[(u-.182,row),(u,row-.232),(u+.182,row),(u,row+.232)],-.08,.17)
            else:
                if i%2==0 and k in [0,n-1]:
                    for j in range(4):
                        rect(F,'Mönstertegel',cocoa,x,-.146,1.03+j*1.171,w-1.51,.346,.286)
                    continue
                rect(F,'Butiksram',cocoa,x,-.088,2.21,w-.72,.246,3.94)
                rect(F,'Skyltfönster',glass,x,-.25,2.15,w-1.026,.139,3.25)
                for j in [-1,0,1]:
                    rect(F,'Stolpe',cocoa,x+j*w*.19,-.371,2.138,.102,.136,3.28)
                rect(F,'Överljus',cocoa,x,-.365,3.19,w-.91,.126,.127)
                for sign in [-1,1]:
                    for j in range(2):
                        u=x+sign*(w*.098+j*w*.191)
                        rect(F,'Spegelfält',sepia,u,-.261,.305,w*.153,.136,.284)
                shade=wine if k%2==0 else '#D7C6A7'
                if i==3 or i==2 and k<5:
                    for m in range(8):
                        u=x+(m-3.5)*w/8
                        panel(frame(t+pi/2,*F(u,0,0)[:2]),'Markis',('#E2DDD0' if m%2 else '#365747'),[(-2.191,3.207),(-.249,4.533),(-.249,4.611),(-2.191,3.285)],0,w/8)
                        rect(F,'Volang','#E2DDD0' if m%2 else '#365747',u,-2.191,3.157,w/8,.077,.216)
                    for s in [-1,1]:
                        line('Konsol',dark,F(x+s*w*.338,-.318,2.712),F(x+s*w*.338,-2.123,3.233),.046)
                    continue
                rect(F,'Markis',shade,x,-.81,3.94,w-.76,1.29,.109)
                rect(F,'Volang',shade,x,-1.444,3.87,w-.76,.091,.249)
                for j in range(7):
                    rect(F,'Markisband',white,x+(j-3)*(w-.76)/7,-1.499,3.825,.091,.045,.134)
                rect(F,'Skyltbräda','#384B5F',x,-.289,4.59,w-1.11,.172,.606)
                for s in [-1,1]:
                    line('Konsol',dark,F(x+s*w*.333,-.328,3.33),F(x+s*w*.333,-1.37,3.89),.036)
    flush()

oldtown()

# Två vattenlinjemodeller. X är längsled och fören pekar mot +X.
def gbg_boats():
    milk,white,blue,navy='#E7DCBE','#F8F9F6','#387FA9','#144B67'
    glass,iron,steel,black,red='#244351','#425566','#A7BAC2','#13232E','#E24D25'
    oak,teak='#974F2D','#DB954E'
    def prism(name,xy,h0,h1,col,top=None):
        n=len(xy)
        pts=[(x,y,h0) for x,y in xy]+[(x,y,h1) for x,y in (top if top else xy)]
        faces=[tuple(range(n-1,-1,-1)),tuple(range(n,n*2))]+[(i,(i+1)%n,(i+1)%n+n,i+n) for i in range(n)]
        mesh(name,pts,faces,col)
    def symmetric(half):
        return [(x,-y) for x,y in half]+list(reversed(half))
    def loft(name,rings,col):
        # Stationer i längdriktningen. Varje ring har motsvarande slag och höjd.
        n=len(rings[0])
        verts=[p for section in rings for p in section]
        faces=[tuple(range(n-1,-1,-1)),tuple(range(len(verts)-n,len(verts)))]
        for row in range(len(rings)-1):
            for i in range(n):
                j=(i+1)%n
                k=n*row
                faces.append((k+i,k+j,k+j+n,k+i+n))
        mesh(name,verts,faces,col)
    def twosided(name,pts,col):
        # En egen vertexslinga på baksidan så att validering inte slår ihop sidorna.
        n=len(pts)
        mesh(name,pts+list(reversed(pts)),[tuple(range(n)),tuple(range(n,n*2))],col)
    def cabin(a,b,w,k):
        return symmetric([(a,w-k),(a+k,w),(b-k,w),(b,w-k)])
    def side(txt,x,s,y,z,size,col):
        label(txt,(x,s*y,z),size,col,(pi/2,0,pi if s>0 else 0))
    def guard(x0,y0,x1,y1,z,h,n,rad=.029):
        for i in range(n+1):
            t=i/n
            x=x0+(x1-x0)*t
            y=y0+(y1-y0)*t
            rod('Stötta',(x,y,z),(x,y,z+h),rad,white)
        for frac in (.33,.667,1):
            rod('Relingsrör',(x0,y0,z+h*frac),(x1,y1,z+h*frac),rad if frac==1 else rad*.66,white)
    def buoy(x,y,z,r):
        for i in range(16):
            p=lambda k:(x+r*cos(k*pi/8),y,z+r*sin(k*pi/8))
            rod('Livboj',p(i),p(i+1),.064,white if i%4==0 else red)
    def bollard(x,y,z):
        box('Pollare',(x,y,z+.03),(.479,.199,.06),iron,.015)
        for d in (-.137,.137):
            cyl('Pollare',(x+d,y,z+.12),.071,.175,black,n=10)
            cyl('Pollare',(x+d,y,z+.218),.093,.037,iron,n=10)
    start('Älvsnabben · Älv-Snabben 4')
    # Smal vattenlinje, utsvängd bog och en mörk kil under den breda landgången.
    hull=symmetric([(-15.53,3.519),(-15.262,3.827),(-14.941,3.964),(-11.417,3.982),(-5,3.985),(3,3.977),(6,3.965),(8,3.923),(9.5,3.776),(11,3.556),(12.47,3.184),(13.36,2.875),(14.78,2.351),(15.526,1.597)])
    def bottom_row(z,k,t,out,fore):
        return [(x+out*min(1,max(0,(x-8)/7.526)),y*(k-(k-t)*min(1,max(0,(x-fore)/(15.526-fore)))**1.72),z) for x,y in hull]
    rings=[bottom_row(.0,.902,.066,-.564,5.08),bottom_row(.371,.933,.236,-.408,5.661),bottom_row(1.169,.985,.796,-.161,6.894),bottom_row(1.497,1,1,0,9.253)]
    loft('Skrov',rings,blue)
    def bow(k,d):
        a,b=rings[k][len(hull)//2-1:len(hull)//2+1]
        return (a[0]+.013,d*(abs(a[1])+.007),a[2])
    for j in range(3):
        mesh('Gummiskydd',[bow(j,-1),bow(j,1),bow(j+1,1),bow(j+1,-1)],[(0,1,2,3)],black)
    prism('Vit rand',hull,1.491,1.596,white)
    prism('Avbärarlist',[(x*1.005,y*1.018) for x,y in hull],1.593,1.751,navy)
    prism('Däck',hull,1.751,1.824,'#7A929F')
    for s in (-1,1):
        for j in range(2):
            x=-9.778+j*3.201
            for k in (-1,1):
                X=x+k*.366
                rod('Stänkskena',(X,s*3.937,.993),(X+.171,s*3.997,1.525),.056,white)
        rod('Slaglist',(-14.861,s*3.981,1.489),(5.864,s*3.981,1.489),.042,steel)
    main=cabin(-15.26,9.68,3.89,.688)
    prism('Salongsdäck',main,1.821,2.706,white)
    prism('Fönsterband',main,2.705,3.902,blue)
    prism('Vit list',main,3.901,4.26,white)
    # Sned övergång från fönsterband till brädgång. Övre förrummet är indraget.
    for s in (-1,1):
        pts=[(7.429,s*3.923,4.104),(8.941,s*3.923,4.104),(9.576,s*3.769,3.036),(9.493,s*3.806,2.719),(8.314,s*3.922,2.729)]
        mesh('Sned sidopanel',pts,[tuple(range(5)) if s>0 else tuple(range(4,-1,-1))],white)
        box('Fönsterkant',(7.561,s*3.918,3.179),(.693,.118,.731),white,.056)
        box('Maskinruta',(7.561,s*3.986,3.204),(.566,.026,.598),glass,.012)
        for j in (0,1):
            x=9.531+j*.71
            rod('Stöttor',(x,s*3.497,1.801),(x,s*3.497,4.126-j*.366),.074,white)
        rod('Snedsträva',(8.281,s*3.906,4.255),(10.904,s*3.533,3.013),.083,white)
        rod('Däcksräcke',(9.403,s*3.517,3.85),(10.229,s*3.517,3.85),.033,steel)
    prism('Soldäck',cabin(-15.36,9.832,4.006,.723),4.248,4.41,white)
    prism('Durk',cabin(-15.12,9.481,3.842,.706),4.408,4.453,'#829CA7')
    for s in (-1,1):
        for i in range(14):
            x=-13.844+i*1.497
            box('Fönstergummi',(x,s*3.902,3.311),(1.431,.054,1.116),'#275774',.025)
            box('Salongsruta',(x,s*3.936,3.311),(1.345,.041,1.054),glass if i%3 else '#2E4957',.02)
            box('Spegling',(x,s*3.959,3.705),(1.339,.013,.165),'#3A5A66')
            if i>=1:
                box('Fönsterpost',(x-.737,s*3.954,3.311),(.063,.036,1.169),steel,.009)
        box('Övergång',(-2.586,s*3.898,2.454),(4.759,.045,1.292),blue)
        for x in (-3.365,-1.876):
            box('Skjutdörr',(x,s*3.966,2.845),(1.398,.035,2.094),blue)
            box('Dörruta',(x,s*3.994,3.291),(1.244,.034,1.048),glass)
            box('Grepp',(x+.546,s*4.025,2.546),(.051,.031,.436),iron)
        box('Ramp',( -2.626,s*3.978,1.764),(3.21,.166,.117),steel)
        side('ÄLV-SNABBEN 4',-11.53,s,3.896,4.064,.268,navy)
        guard(-14.59,s*3.79,3.23,s*3.79,4.446,1.021,12)
        guard(-14.59,s*3.79,-15.08,s*3.187,4.446,1.021,1)
        for x in (-10.751,-8.93,-7.11,-5.29,-3.47,-1.65,.17):
            box('Sittbänk',(x,s*1.737,4.861),(.49,1.517,.089),teak,.026)
            box('Ryggstöd',(x-.226,s*1.737,5.057),(.079,1.517,.357),oak,.027,(0,-.114,0))
            for d in (-.552,.552):
                box('Bänkstöd',(x,s*1.737+d,4.646),(.144,.101,.413),steel)
        # Förens sneda brädgång följer skrovets avsmalning.
        for (x0,y0,h0),(x1,y1,h1) in zip(((8.839,3.888,1.364),(10.993,3.531,1.311),(12.439,3.141,1.261)),((10.993,3.531,1.311),(12.439,3.141,1.261),(14.601,2.322,.082))):
            pts=[(x0,s*(y0+k),1.804+d*h0) if not q else (x1,s*(y1+k),1.804+d*h1) for d in (0,1) for q,k in ((0,-.115),(1,-.115),(1,0),(0,0))]
            faces=[(3,2,1,0),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)]
            mesh('Brädgång',pts,faces if s>0 else [tuple(reversed(f)) for f in faces],white)
        label('4',(11.782,s*3.326,2.495),.893,black,(pi/2,0,-s*.26345+(pi if s>0 else 0)))
        rod('Rampfäste',(14.623,s*1.251,1.857),(15.171,s*1.122,2.721),.073,iron)
        rod('Kolvstång',(15.171,s*1.122,2.721),(15.383,s*1.096,3.04),.038,steel)
        cyl('Gångjärn',(15.342,s*.928,1.861),.091,.414,iron,(0,pi/2,0),12)
        for k in range(3):
            box('Varningsfält',(15.568,s*(.184+k*.349),2.923),(.072,.18,.156),'#F3CC36',.01)
        box('Brandskåp',(9.861,s*2.841,2.531),(.231,.418,.696),red,.034)
        box('Skåplucka',(9.991,s*2.841,2.531),(.036,.366,.632),'#AB392A',.016)
        box('Handtag',(10.019,s*2.731,2.536),(.037,.045,.211),steel,.009)
        for j in range(5):
            box('Ventilationsgaller',(-14.63,s*3.899,2.062+j*.093),(.537,.028,.052),iron)
        for x in (-13.014,-6.803,1.038,5.509):
            box('Avbärarplatta',(x,s*4.014,1.819),(.875,.139,.149),navy,.03)
        for x in (-14.414,1.559):
            cyl('Räddningsljus',(x,s*3.676,5.688),.086,.452,steel,n=12)
            cyl('Markeringsljus',(x,s*3.676,5.982),.123,.186,'#FAAB3C',n=12)
        guard(12.733,3.00*s,14.737,2.214*s,1.821,1.051,2)
        guard(14.737,s*2.214,15.46,s*1.514,1.82,1.051,1)
        guard(15.46,s*1.514,15.46,s*1.096,1.82,1.051,1)
        bollard(10.731,3.156*s,1.827)
        for x in (6.16,6.927,7.694,8.461):
            box('Spygatt',(x,s*3.901,1.96),(.359,.027,.154),black,.013)
        for x in (-10.79,-8.922,-7.055,-5.19,-3.324):
            cyl('Livflotte',(x,s*3.222,5.31),.355,1.583,white,(0,pi/2,0),20)
            for sign in (-1,1):
                cyl('Ändkåpa',(x+sign*.796,s*3.222,5.31),.281,.083,white,(0,pi/2,0),16)
            for d in (-.514,.514):
                cyl('Surrning',(x+d,s*3.216,5.333),.386,.066,iron,(0,pi/2,0),12)
                box('Vagga',(x+d,s*3.216,4.752),(.097,.406,.586),iron)
        buoy(.88,s*3.843,5.017,.328)
        buoy(-10.566,s*3.843,5.017,.328)
        # Räddningsstegar med grepp ovanför relingen vid akterdäck.
        for x in (-14.064,-13.534):
            rod('Stegsida',(x,s*4.043,1.129),(x,s*4.043,5.468),.037,steel)
            rod('Överböj',(x,s*4.043,5.468),(x,s*3.786,5.468),.037,steel)
        for j in range(13):
            rod('Stegpinne',(-14.062,s*4.047,1.26+.316*j),(-13.536,s*4.047,1.26+.316*j),.025,steel)
        if not low:
            for x in (-10.751,-8.93,-7.11,-5.29,-3.47,-1.65,.17):
                for v in (-.122,0,.122):
                    box('Sittbräda',(x+v,s*1.737,4.912),(.106,1.49,.018),'#E1B271')
                box('Rygglist',(x-.203,s*1.737,5.249),(.109,1.511,.057),teak)
        # Dekorrand och en av de två bakåtlutande ventilationshuvarna.
        lower=cabin(-13.611,-10.761,.534,.126)
        foot=[(x,y+s*2.56) for x,y in lower]
        crown=[(-13.233+(x+12.186)*.662,y*.812+s*2.56) for x,y in lower]
        prism('Ventilationshuv',foot,4.414,7.239,milk,crown)
        for i in range(2):
            x=-12.525-i*.251
            box('Maskingaller',(x,s*3.033,6.486),(.123,.041,.196),black,.018)
        for d in (-.235,.235):
            cyl('Utlopp',(-13.373+d,s*2.554,7.343),.161,.211,black,n=12)
        for k in range(5):
            box('Galler',(-13.332,s*3.032,5.954+.101*k),(.674,.068,.053),iron)
        # Trappsteg och ledstänger från soldäck till styrhyttens akterdörr.
        for k in range(4):
            box('Trappsteg',(1.025+.246*k,s*2.136,4.51+k*.155),(.272,.886,.076),steel,.013)
        for y in (1.676,2.591):
            rod('Handledare',(.97,s*y,5.47),(1.969,s*y,6.061),.031,white)
            rod('Räckesstolpe',(.974,s*y,4.539),(.974,s*y,5.47),.034,white)
        box('Styrhyttsdörr',(1.911,s*2.117,5.279),(.34,.821,.933),white,.043)
        box('Dörruta',(1.732,s*2.117,5.47),(.038,.649,.439),glass,.013)
    guard(-15.084,-3.187,-15.084,3.187,4.443,1.028,6)
    for s in (-1,1):
        for i in range(2):
            box('Entré',(9.715,s*(.727+1.527*i),2.977),( .087,1.403,2.249),iron,.033)
            box('Glas',(9.769,s*(.727+1.527*i),3.207),(.039,1.264,1.512),glass)
        box('Ledstång',(9.803,s*.157,2.822),(.069,.06,.648),white)
        for i in range(4):
            box('Akterruta',(-15.282,s*(.393+i*.777),3.28),(.06,.704,.936),glass,.027)
    box('Linjeskylt',(9.823,0,4.005),(.165,2.988,.446),black,.041)
    label('285  Stenpiren',(9.917,0,4.011),.359,'#FBA739',(pi/2,0,pi/2))
    box('Bogvisir',(15.521,0,1.689),(.427,2.347,.253),black,.041)
    box('Landgång',(15.441,0,2.493),(.219,2.146,1.413),steel,.026)
    for j in range(7):
        box('Landgångsprofil',(15.567,-.955+j*.317,2.49),(.062,.04,1.311),white)
    box('Led',(15.422,0,3.251),(.414,2.276,.209),black,.053)
    # Styrhytt med utåtlutande glasband
    a,b=cabin(1.626,9.624,3.812,1.182),cabin(2.19,9.039,3.352,1.01)
    prism('Bryggfundament',a,4.414,5.593,white,b)
    top=cabin(1.835,9.446,3.769,1.146)
    prism('Bryggruta',b,5.592,7.074,glass,top)
    for i,((x,y),(X,Y)) in enumerate(zip(b,top)):
        x1,y1=b[(i+1)%8]
        X1,Y1=top[(i+1)%8]
        n=4 if abs(x1-x)>3 else 3 if abs(y1-y)>3 else 1
        for k in range(n):
            t=k/n
            rod('Fönsterpost',(x+(x1-x)*t,y+(y1-y)*t,5.572),(X+(X1-X)*t,Y+(Y1-Y)*t,7.116),.076,white)
    prism('Bryggtak',cabin(1.657,9.646,3.974,1.223),7.071,7.276,blue)
    prism('Tak',cabin(1.775,9.538,3.869,1.148),7.275,7.338,white)
    for txt,z,size in (('ÄLV-',5.196,.397),('SNABBEN 4',4.859,.418)):
        label(txt,(9.624-(z-4.414)*.585/1.179+.011,0,z),size,black,(pi/2-atan(.585/1.179),0,pi/2))
    for t in (-1,1):
        # Vingspeglar på stag över fördäck.
        rod('Spegelarm',(9.267,t*2.514,7.073),(10.384,t*3.431,6.654),.026,iron)
        rod('Spegelstag',(9.627,t*2.168,7.159),(10.384,t*3.431,6.654),.023,iron)
        box('Spegel',(10.384,t*3.431,6.446),(.144,.392,.496),iron,.068)
        box('Spegelglas',(10.306,t*3.431,6.451),(.029,.34,.401),glass,.014)
    for y in (-1.63,0,1.63):
        def pane(t,z): return (9.039+(z-5.592)*.407/1.482+.085,t,z)
        rod('Torkare',pane(y-.214,6.977),pane(y+.182,6.113),.022,black)
        rod('Torkarblad',pane(y-.409,5.89),pane(y+.602,6.276),.028,iron)
    for t in (-1,1):
        rod('Stag',(4.391,0,10.538),(3.232,t*2.826,7.353),.012,steel)
        box('Luftintag',(2.788,t*1.847,7.53),(1.103,.717,.394),white,.043)
        for i in range(4):
            box('Spjäll',(2.801,t*2.217,7.421+i*.069),(.903,.034,.035),iron)
    cyl('Tyfon',(7.449,-1.276,7.589),.162,.698,milk,(0,pi/2,0),16)
    cyl('Tyfonmynning',(7.789,-1.276,7.589),.228,.207,white,(0,pi/2,0),16)
    cyl('Tyfongaller',(7.899,-1.276,7.589),.191,.022,iron,(0,pi/2,0),16)
    box('Tyfonfäste',(7.363,-1.276,7.421),(.259,.162,.213),steel,.028)
    box('Akterskylt',(-15.354,0,4.056),(.084,4.58,.411),white,.011)
    label('ÄLV-SNABBEN 4',(-15.401,0,4.059),.345,navy,(pi/2,0,-pi/2))
    for s in (-1,1):
        label('ÄLV-SNABBEN 4',(5.638,s*3.592,5.008),.46,navy,(pi/2-.372,0,pi if s>0 else 0))
        rod('Antenn',(5.019,2.699*s,7.317),(5.019,2.699*s,9.013),.024,steel)
        box('Sidoljus',(8.19,s*3.321,7.446),(.267,.203,.217),red if s>0 else '#189A62',.029)
        cyl('Strålkastare',(8.809,s*2.182,7.548),.156,.309,iron,(0,pi/2,0),12)
        cyl('Lins',(8.971,s*2.182,7.548),.122,.023,milk,(0,pi/2,0),12)
    prism('Mast',cabin(5.089,5.967,.21,.066),7.303,10.727,milk,cabin(4.244,4.491,.111,.038))
    cyl('Topplanterna',(4.372,0,10.819),.102,.218,black,n=12)
    for z,x,w in ((8.222,5.209,3.956),(9.612,4.748,2.387)):
        box('Rå',(x,0,z),(.123,w,.106),white,.012)
        for s in (-1,1):
            cyl('Lanterna',(x,s*w*.454,z+.159),.087,.22,iron,n=10)
    cyl('Radarfot',(6.862,0,7.692),.172,.846,steel,n=12)
    box('Radar',(6.862,0,8.137),(.367,2.71,.196),white,.048)
    rod('Vimpelstång',(-14.818,0,4.446),(-15.442,0,7.442),.041,steel)
    # Svensk flagga med 5:2:9 och 4:2:4.
    cuts=(0,.217,.45,.63,.818,1.061,1.269,1.44)
    for z0,z1,middle in ((0,.36,False),(.36,.54,True),(.54,.9,False)):
        for i,(l,r) in enumerate(zip(cuts,cuts[1:])):
            def flag(x,z):
                return (-15.227-(z*.208)-x,.126*sin(x*5.204),6.471+z-.075*x+.027*sin(x*7))
            twosided('Flaggduk',[flag(l,z0),flag(r,z0),flag(r,z1),flag(l,z1)],'#FFCF2E' if middle or i==2 else '#006AA7')

    start('Paddan 4 · Kanalbåt')
    half=[(-8.16,.437),(-8.017,1.228),(-7.661,1.654),(-7.112,1.902),(-5.306,2.038),(4.994,2.038),(6.319,1.887),(7.229,1.483),(7.663,1.119),(7.989,.671),(8.183,.365),(8.218,.091)]
    rim=symmetric(half)
    edge=[(x*.977,y*(.931 if x<5 else .931-.357*((x-5)/3.218)**2)) for x,y in rim]
    prism('Botten',[(x*.987,y*.946) for x,y in edge],0,.097,navy,edge)
    prism('Skrov',edge,.097,.424,'#EFEADB',[(x*.991,y*.967) for x,y in rim])
    prism('Däck',[(x*.976,y*.939) for x,y in rim],.423,.475,oak)
    for i,(x,y) in enumerate(rim):
        X,Y=rim[(i+1)%len(rim)]
        def pt(x,y,z,inner=False):
            return ((x-(.12 if x>0 else -.12) if inner else x)*(.989 if z<.5 else 1), (y-(.088 if y>0 else -.088) if inner else y)*(.965 if z<.5 else 1),z)
        v=[pt(a,b,z,inner) for z in (.411,.902) for a,b,inner in ((x,y,False),(X,Y,False),(X,Y,True),(x,y,True))]
        mesh('Fribord',v,[(3,2,1,0),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)],'#F9F4E6')
        rod('Relingslist',(x,y,.9),(X,Y,.9),.073,oak)
        rod('Fender',(x,y,.796),(X,Y,.796),.036,black)
    prism('Fördäck',symmetric(half[6:]),.838,.911,teak)
    for s in (-1,1):
        for (x,y),(X,Y) in zip(half[6:],half[7:]):
            rod('Relingslist i trä',(x,s*y,.937),(X,s*Y,.937),.056,teak)
        rod('Stävbeslag',(8.051,.025*s,.096),(8.164,.061*s,.421),.022,steel)
        rod('Stävbeslag',(8.164,.061*s,.421),(8.236,.079*s,.926),.022,steel)
    rod('Flaggstång',(-7.832,0,.926),(-8.1,0,1.779),.018,steel)
    for a,b,col in ((1.389,1.549,'#006AA7'),(1.549,1.623,'#FFCF2E'),(1.623,1.779,'#006AA7')):
        for l,r in ((0,.194),(.194,.273),(.273,.627)):
            pts=[(-7.832-(z-.926)*.314-d,.077*sin(d*8),z-.098*d) for d,z in ((l,a),(r,a),(r,b),(l,b))]
            twosided('Flaggduk',pts,'#FFCF2E' if l==.194 else col)
    prism('Akterdäck',symmetric(half[:4]+[(-6.697,1.839)]),.852,.905,teak)
    for j in range(-2,3):
        box('Gångribba',(-.794,j*.121,.482),(11.543,.108,.023),teak if j%2 else '#C9864A')
    for k in range(7):
        box('Däcksnåt',(6.594+k*.196,0,.913),(.012,3.241-k*.391,.008),oak)
    for s in (-1,1):
        q=s*.367
        box('Akterlucka',(-7.321,q,.921),(.774,.679,.035),oak,.015)
        box('Luckfyllning',(-7.321,q,.941),(.708,.619,.017),teak)
        box('Luckring',(-7.094,q,.954),(.054,.157,.021),steel)
        for k in range(12):
            x=-5.883+k*.856
            box('Mässingsbeslag',(x-.229,s*.322,1.081),(.062,.166,.024),'#BD8E40')
            box('Ramlist',(x,s*1.882,.635),(.041,.045,.323),oak)
        for i in range(12):
            x=-5.883+i*.856
            y=s*1.081
            for d in (-.144,0,.144):
                box('Sittbräda',(x+d,y,.742),(.126,1.539,.054),teak,.015)
            for k in range(2):
                box('Ryggbräda',(x-.215-.022*k,y,.878+.135*k),(.062,1.537,.115),oak,.016,(0,-.153,0))
            for d in (-.553,.553):
                box('Bänkgavel',(x,y+d,.618),(.299,.055,.285),iron,.012)
                box('Stöd',(x-.188,y+d,.832),(.054,.055,.49),iron,.012,(0,-.151,0))
        label('PADDAN',(1.561,s*1.992,.509),.51,black,(pi/2+atan(.1453),0,pi if s>0 else 0))
        label('4',(5.612,s*1.918,.539),.414,black,(pi/2+atan(.149),0,-s*.1134+(pi if s>0 else 0)))
        for x in (-4.65,-2.323,2.526):
            box('Relingsbeslag',(x,s*2.038,.899),(.081,.156,.147),steel,.024)
        cyl('Lanterna',(6.784,s*1.422,.971),.081,.127,red if s>0 else '#187557',n=12)
        bollard(-7.324,s*1.134,.917)
        buoy(-6.435,s*1.705,.742,.211)
        for k in range(3):
            box('Insteg',(4.724,s*(1.106+.319*k),.52+.135*k),(.539,.32,.151),teak,.016)
    for s in (-1,1):
        # Träram och välvda sidor på den äldre vindskyddsvarianten.
        curve=[(4.188,.938),(4.317,1.192),(4.497,1.412),(4.688,1.531),(4.993,1.591),(6.114,1.591),(6.333,.936)]
        pts=[(x,s*(1.967-.073*(x-4.188)-.178*(z-.938)),z) for x,z in curve]
        twosided('Sidoruta',pts,'#39535D')
        for p,q in zip(pts,pts[1:]+pts[:1]):
            rod('Rambåge i trä',p,q,.043,teak)
        rod('Spröjs',(5.571,s*1.867,.935),(5.617,s*1.745,1.591),.032,oak)
        rod('Handräcke',(4.123,s*1.849,.475),(4.123,s*1.849,.934),.024,steel)
        for j in range(2):
            cyl('Instrumentring',(5.232+j*.174,s*.443,1.226),.075,.022,steel,n=12)
            cyl('Mätare',(5.232+j*.174,s*.443,1.241),.061,.012,black,n=12)
            rod('Visare',(5.232+j*.174,s*.443,1.253),(5.261+j*.174,s*.476,1.253),.007,white)
    for s in (-1,1):
        glass_pts=[(6.333,s*1.811,.936),(6.114,s*1.71,1.591),(6.319,0,1.591),(6.514,0,.936)]
        twosided('Vindruta',glass_pts,glass)
        for j,(a,b) in enumerate(zip(glass_pts,glass_pts[1:]+glass_pts[:1])):
            if j==2 and s>0: continue
            rod('Vindrutebåge i trä',a,b,.039,oak)
        rod('Solreflex',(6.156,s*1.672,1.493),(6.363,0,1.493),.015,steel)
    rod('Reglage',(5.113,-.515,1.211),(5.037,-.515,1.479),.014,iron)
    cyl('Reglageknopp',(5.036,-.516,1.481),.039,.061,red,n=10)
    box('Pulpet',(5.391,0,.817),(.657,1.254,.681),milk,.082)
    box('Instrumentpanel',(5.319,0,1.166),(.856,1.354,.104),oak,.027)
    box('Stol',(4.677,0,.866),(.545,.753,.139),iron,.046)
    cyl('Piedestal',(4.679,0,.651),.108,.384,steel,n=12)
    rod('Rattstång',(5.238,0,1.202),(4.996,0,1.34),.028,iron)
    for i in range(12):
        def spoke(k):return (4.997+.107*cos(k*pi/6),.201*sin(k*pi/6),1.34+.16*cos(k*pi/6))
        rod('Ratt',spoke(i),spoke(i+1),.019,black)
        if i%4==0:rod('Eker',(4.997,0,1.34),spoke(i),.012,steel)
    bollard(7.21,0,.918)
    for d in (-.611,.611):
        box('Högtalare',(6.627,d,1.016),(.28,.311,.207),white,.043)
        cyl('Högtalargaller',(6.481,d,1.019),.084,.033,iron,(0,pi/2,0),12)
gbg_boats()

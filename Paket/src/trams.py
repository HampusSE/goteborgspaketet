# Extra spårvagnar. Läs in transit.py först.
def gbg_series(v):
    thirtyone=v.kind=='M29' # grundprofil med hög fönsterbröstning
    H,W=v.H,v.W
    blue,white,steel,dark,glass,metal=v.blue,v.ivory,v.steel,v.dark,v.glass,v.metal
    amber,red=v.amber,v.red
    white='#F9F3E2'
    shell,panel,window,door=v.shell,v.panel,v.window,v.door
    fbox,ftext,symtext=v.fbox,v.ftext,v.symtext
    dest=v.variant['dest']
    number='314' if thirtyone else '422'
    if thirtyone:
        # M31 har hög golvnivå i de båda äldre M21-delarna och en bredare instegssektion i mitten.
        segments=[(-H,-5.13),(-4.37,3.83),(4.59,H)]
        joints=[(-4.75,.76),(4.21,.76)]
        bogies=[-11.86,-4.75,4.21,11.86]
        accent='#187FAE'
        pale='#F9F3E2'
    else:
        # Sirio med fem korta moduler och två hängande mellandelar.
        segments=[(-H,-8.99),(-8.34,-3.22),(-2.61,.91),(1.54,6.83),(7.48,H)]
        joints=[((a[1]+b[0])/2,b[0]-a[1]) for a,b in zip(segments,segments[1:])]
        bogies=[-10.446,-.84,9.671]
        accent='#3985B5'
        pale='#F1F1E8'
    for a,b in segments:
        x=(a+b)/2
        L=b-a
        box('Underrede',(x,0,.298),(L-.181,2.211,.29),dark,.07)
        if thirtyone:
            shell(a,b,.189,.364,blue,.057,0)
            shell(a,b,.364,1.406,blue)
            shell(a,b,1.406,3.023,pale)
            v.dome(a,b,3.023,3.168,white,.226)
        else:
            shell(a,b,.126,.26,blue,.057,0)
            shell(a,b,.26,1.007,blue)
            shell(a,b,1.007,2.533,dark)
            shell(a,b,2.533,2.849,white)
            v.dome(a,b,2.849,3.205,white,.306)
        for t in (-1,1):
            box('List',(x,t*W,.196),(L-.632,.018,.048),accent)
            if thirtyone:
                box('Kantlist',(x,t*W,.684),(L-.837,.022,.031),'#215677')
                if abs(x)>6:
                    for q in (-.879,.879):
                        v.strip('Stolpe',x+q,t,2.865,.036,.366,'#CDCBC4',.011)
            else:
                box('Ränna',(x,t*W,2.752),(L-1.742,.028,.034),metal)
                for k in (-1,1):
                    panel('Markör',x+k*(L-.82)*.39,t,.832,.126,.058,amber,.046,.023)
                if L>4 and L<5.4:
                    for k in range(-9,10):
                        panel('Takgaller',x+k*.095,t,2.947,.035,.152,metal,-.044,.009,.05)
        if abs(x)>7 or (not thirtyone and L<4):
            box('Takaggregat',(x,0,3.21),(min(L-.51,2.65),1.383,.167),steel,.071)
            for t in (-1,1):
                cyl('Luftintag',(x+t*.544,0,3.306),.433,.047,metal,n=16)
                for k in range(5):
                    box('Galler',(x+t*.544,0,3.338),(.838,.025,.02),steel,0,(0,0,k*pi/5))
        elif not thirtyone:
            box('Takinstallation',(x,0,3.225),(2.711,1.973,.141),metal,.042)
            for k in range(-9,10):
                box('Ventilationsgaller',(x+.135*k,0,3.304),(.041,1.685,.038),steel)
    for x,L in joints:
        box('Boggiövergång',(x,0,1.604),(L+.055,2.417,2.786),dark,.045)
        for k in range(9):
            box('Veck',(x+L*(k-4)/9,0,1.635),(.047,2.51,2.927),'#414951',.017)
    for x in bogies:
        for i in (-1,1):
            cyl('Axel',(x+i*.81,0,.309),.068,1.564,dark,(pi/2,0,0),12)
            for t in (-1,1):
                cyl('Hjul',(x+i*.81,.75*t,.309),.309,.119,metal,(pi/2,0,0),8 if globals().get('low') else 24)
        if not thirtyone:
            for t in (-1,1):
                panel('Hjulskydd',x,t,.39,2.766,.421,accent,.004,.094)
                panel('Kåpa',x,t,.372,2.735,.41,blue,.018,.085)
                for q in (-.81,.81):
                    panel('Lucklås',x+q,t,.539,.106,.036,metal,.038,.006)
    def display(x,t,z,w):
        panel('Destinationsskylt',x,t,z,w,.299,dark,.061,.025)
        symtext('3  '+dest,x,t,z,min(.226,w/(.57*len(dest)+2)),amber,.077)
    for t in (-1,1):
        if thirtyone:
            if t<0:
                for x in (-13.801,-8.15,7.991,13.807):
                    door(x,t,1.615,fold=True)
                outer=[-12.14,-10.141,-6.183,5.854,10.122,12.181]
                door(-.27,t,1.63,accessible=True)
                for q in (-.387,.387):
                    panel('Nedre glaslist',-.27+q,t,1.176,.464,.463,dark,.061,.048)
                    panel('Nedre dörrglas',-.27+q,t,1.176,.391,.399,glass,.076,.029)
                    v.strip('Ledstång',-.27+q,t,1.183,.029,.332,amber,.091)
                # Utdragbar instegsramp, försänkt under mittdörren.
                box('Ramp',(-.27,t*1.363,.247),(1.714,.112,.094),steel,.017)
                v.strip('Rampskydd',-.27,t,.233,1.575,.033,amber,.097)
            else:
                outer=[-13.823,-12.14,-10.141,-8.15,-6.183,5.854,7.991,10.122,12.181,13.854]
            for d in (-1,1):
                X=lambda q:d*(H-q)
                v.sidepoly('Förarruta',t,[(X(.192),1.656),(X(.452),1.663),(X(.452),2.521),(X(.302),2.521)],glass,.013)
            for i,x in enumerate(outer):
                panel('Rutram',x,t,2.038,1.589,.981,dark,.006,.117)
                panel('Salongsruta',x,t,2.038,1.505,.907,glass,.021,.081)
                panel('Övre ruta',x,t,2.348,1.504,.233,v.sky,.036,.059)
                panel('Spröjs',x,t,2.227,1.542,.033,steel,.051,.011)
                if i%2==0:
                    panel('Vädringslucka',x,t,2.364,.033,.257,metal,.05,.009)
            # Karakteristisk sänkt fönsterlinje på låggolvsdelen
            for sign in (-1,1):
                c=-.27
                X=lambda d:c+sign*d
                v.sidepoly('Låggolvsfält',t,[(X(.84),1.573),(X(.84),.857),(X(3.21),.857),(X(4.012),1.28),(X(4.012),1.573)],pale,.018)
                for k,col in ((0,dark),(.058,glass)):
                    v.sidepoly('Sned sidoglasning',t,[(X(2.441+k),2.431-k),(X(3.812-k),2.431-k),(X(3.812-k),1.339+k),(X(3.131),1.043+k),(X(2.441+k),1.043+k)],col,.026+k*.16)
                panel('Ram',X(1.69),t,1.74,1.351,1.399,dark,.026,.067)
                panel('Glas',X(1.69),t,1.74,1.252,1.3,glass,.04,.055)
                for q in (1.69,3.12):
                    panel('Spröjs',X(q),t,2.155,1.323,.037,steel,.053,.011)
                panel('Servicelucka',X(2.41),t,.476,.846,.332,accent,.018,.043)
                panel('Luckhandtag',X(2.41),t,.596,.116,.032,metal,.035,.015)
            if t>0:
                panel('Ram',-.27,t,1.741,1.633,1.408,dark,.031,.071)
                panel('Salongsruta',-.27,t,1.741,1.547,1.309,glass,.045,.059)
            display(-12.14,t,2.332,1.527)
            display(12.181,t,2.332,1.502)
            for q in (-2.573,2.047):
                v.strip('Hjulhusets skarv',q,t,.398,1.109,.371,'#105B83',.044)
                v.strip('Inspektionslucka',q,t,.388,1.074,.34,'#2187B4',.047)
                v.strip('Lucklås',q,t,.494,.083,.026,steel,.052)
            for x,txt,col in ((-11.04,'HAGA  /  FIKA','#17424B'),(10.98,'ÄLVSBORG','#843F32')):
                panel('Affischram',x,t,1.20,2.733,.548,steel,.004,.04)
                panel('Affisch',x,t,1.20,2.66,.481,col,.019,.031)
                symtext(txt,x,t,1.2,.243,white,.036)
            v.depot_plate(5.485,t,.969,number)
            for x in (-11.037,11.027):
                for i in range(5):
                    v.strip('Ventilationsgaller',x,t,.264+i*.066,1.496,.028,'#125577',.006)
                for d in (-1,1):
                    v.strip('Luckspringa',x+d*.932,t,.469,.015,.477,accent,.009)
                    v.strip('Lås',x+d*.784,t,.598,.096,.033,steel,.012)
            for x in (-6.175,5.865):
                for d in (-1,1):
                    v.strip('Plåtskarv',x+d*.751,t,.893,.014,1.263,'#2E6394',.006)
            for x in (-9.173,7.004):
                v.strip('Sidoblinkers',x,t,1.329,.124,.071,amber,.028)
        else:
            if t<0:
                for x in (-12.94,-5.207,3.504,12.114):
                    door(x,t,1.768,accessible=x==3.504)
            for i,x in enumerate([-10.609,-6.989,-1.944,-.443,5.626,8.593,10.273]+([-12.94,-5.207,3.504,12.114] if t>0 else [])):
                wid=2.835 if i==0 else 1.77 if i in (1,4) else 1.333 if i in (2,3) else 1.54
                panel('Sidofönster',x,t,1.757,wid,1.192,glass,.003,.055)
                panel('Öppningsruta',x,t,2.184,wid,.265,v.sky,.018,.041)
                panel('Öppningslist',x,t,2.036,wid,.024,metal,.032,.006)
                if i==0: panel('Mittpost',x,t,1.757,.055,1.206,dark,.045,.006)
            display(-6.989,t,2.218,1.751)
            display(10.273,t,2.227,1.482)
            v.depot_plate(.529,t,.794,number)
            for x in (-10.446,-.838,9.671):
                for j in range(6):
                    v.strip('Luftgaller',x,t,.284+j*.038,.921,.014,'#235073',.036)
                for q in (-1.249,1.249):
                    v.strip('Fäste',x+q,t,.373,.027,.221,steel,.033)
            v.strip('Fönsterpost',.312,t,1.747,.077,1.488,dark,.061)
            for x in (-7.267,5.568,9.418):
                v.strip('Lås',x,t,.668,.149,.034,metal,.027)
            for end in (-1,1):
                v.sidepoly('Vit A-stolpe',t,[(end*13.087,.996),(end*14.173,.996),(end*13.726,2.558),(end*13.024,2.558)],white,.007)
                v.sidepoly('Förarruta',t,[(end*13.155,1.092),(end*13.952,1.092),(end*13.523,2.402),(end*13.116,2.402)],glass,.016)
                v.strip('Sidoblinkers',end*13.879,t,.846,.146,.069,amber,.013)
    # Fronten skiljer sig från den lodräta bakstammen.
    for s in (-1,1):
        if thirtyone and s<0:
            # Rak bakstam med tredelat glas och fluorescerande band.
            for k,c in ((0,dark),(.037,glass)):
                v.shield('Akterruta',s,[(-.619+k,1.635+k),(.619-k,1.635+k),(.619-k,2.573-k),(-.619+k,2.573-k)],c,.024+k*.3)
                for t in (-1,1):
                    v.shield('Akterhörn',s,[(t*y,z) for y,z in ((.661+k,1.636+k),(1.134-k,1.735+k),(1.134-k,2.57-k),(.661+k,2.57-k))],c,.022+k*.31)
            v.shield('Glasreflex',s,[(-.574,2.526),(.574,2.526),(.574,2.391),(-.574,2.287)],v.sky,.044)
            fbox('Reflexband',s,0,2.947,1.939,.159,'#F45B23')
            fbox('Linjekassett',s,0,2.856,.461,.376,'#134981',.054,.048)
            ftext('3',s,0,2.856,.381,white,.083)
            fbox('Vagnsnummer',s,0,1.004,.502,.257,'#105279')
            ftext(number,s,0,1.004,.227,white,.04)
            for t in (-1,1):
                fbox('Bakljus',s,t*.518,1.136,.235,.391,dark)
                fbox('Hörnmarkör',s,t*.987,2.769,.062,.141,amber)
                for z,col in ((1.228,amber),(1.044,red)):
                    cyl('Baklykta',(-H-.041,t*.518,z),.078,.032,col,(0,pi/2,0),16)
            fbox('Delningslist',s,0,.732,2.227,.034,accent)
            fbox('Bakre kjol',s,0,.499,2.143,.399,blue,.12,.028,.052)
        elif thirtyone:
            # M31 har en trapetsformad förarruta flankerad av två smala hörnrutor.
            for d,col in ((0,dark),(.047,glass)):
                pts=[(-.735+d,1.626+d),(.735-d,1.626+d),(.819-d,1.703+d),(1.041-d,2.492-d),(.966-d,2.566-d),(-.966+d,2.566-d),(-1.041+d,2.492-d),(-.819+d,1.703+d)]
                v.shield('Vindruta',s,pts,col,.018+d*.331)
            for t in (-1,1):
                v.shield('Hörnknut',s,[(t*.874,1.631),(t*1.153,1.631),(t*1.153,2.534),(t*1.073,2.534)],dark,.019)
                v.shield('Hörnruta',s,[(t*.946,1.684),(t*1.121,1.684),(t*1.121,2.399)],glass,.023)
            v.shield('Himmelsreflex',s,[(-.894,2.348),(.916,2.256),(.957,2.463),(-.942,2.463)],v.sky,.039)
            fbox('Linjedisplay',s,0,2.822,1.683,.398,dark,.061,.029,.024)
            fbox('Linjefärg',s,-.619,2.822,.382,.362,'#134981',.012,.067)
            ftext('3',s,-.619,2.818,.357,white,.079)
            ftext(dest,s,.193,2.818,.239 if len(dest)<10 else .167,amber,.075)
            fbox('Huv',s,0,.514,2.114,.528,blue,.134,.021,.057)
            fbox('Kåpskarv',s,0,.741,2.089,.026,accent,.022,.085)
            fbox('Lyktram',s,0,1.224,.749,.354,'#154D65')
            for t in (-1,1):
                fbox('Vagnsnummer',s,t*.786,1.162,.419,.197,'#105279',.024,.019)
                ftext(number,s,t*.786,1.162,.183,white,.036)
                for radius,d,col in ((.143,.05,dark),(.109,.079,white)):
                    cyl('Strålkastare',(s*(H+d),t*.191,1.223),radius,.042,col,(0,pi/2,0),16)
        else:
            # Sirio har en djupt indragen vindruta och ett avrundat vitt band kring lyktorna.
            v.shield('A-stolpar',s,[(-1.134,1.004),(1.134,1.004),(1.134,2.583),(-1.134,2.583)],white,.014)
            v.shield('Vindruteram',s,[(-.901,1.398),(.901,1.398),(1.047,2.759),(-1.047,2.759)],dark,.023)
            v.shield('Vindruta',s,[(-.869,1.448),(.869,1.448),(.991,2.377),(-.991,2.377)],glass,.033)
            v.shield('Himmelsreflex',s,[(-.951,2.197),(.965,2.081),(.983,2.351),(-.982,2.351)],v.sky,.041)
            if s==1:
                v.shield('Linjenummerfält',s,[(-.939,2.428),(-.563,2.428),(-.563,2.733),(-.959,2.733)],'#134981',.033)
                ftext('3',s,-.752,2.574,.299,white,.044)
                ftext(dest,s,.147,2.573,.263 if len(dest)<10 else .181,amber,.044)
            else:
                fbox('Bakskylt',s,0,2.56,.412,.348,'#134981',.017,.041)
                ftext('3',s,0,2.56,.328,white,.056)
                for r,col,d in ((.086,dark,.041),(.058,red,.062)):
                    cyl('Toppljus',(s*(v.nose(2.845,s)+d),0,2.845),r,.022,col,(0,pi/2+.198,0),16)
                for t in (-1,1):
                    v.shield('Slutljussarg',s,[(t*y,z) for y,z in ((.401,1.099),(.53,1.036),(.799,1.082),(.988,1.337),(.919,1.468),(.697,1.309),(.411,1.269))],dark,.027)
            ftext(number,s,0,.764,.249,'#071A29')
            for t in (-1,1):
                for y,z,col in ((.527,1.162,white),(.743,1.206,amber),(.886,1.344,white)):
                    for r,dep,c in ((.091,.028,steel),(.072,.048,dark),(.058,.071,col if s==1 else red)):
                        cyl('Lins',(s*(v.nose(z,s)+dep),t*y,z),r,.022,c,(0,pi/2-s*atan(v.incline(s)),0),16)
            fbox('Stötfångare',s,0,.321,2.13,.321,blue,.15,.037,.066)
            fbox('Kåpskarv',s,0,.349,1.271,.212,accent,.029,.101)
            fbox('Kåpa',s,0,.351,1.232,.177,blue,.031,.106)
            for t in (-1,1):
                fbox('Reflex',s,t*.737,.531,.119,.039,amber,.031,.023)
                fbox('Kåplås',s,t*.376,.552,.128,.047,metal,.048,.045)
                fbox('Takmarkör',s,t*.761,2.795,.131,.057,red if s<0 else white,.031,.023)
        if s==1:
            for t in (-1,1):
                x=v.nose(2.505)
                rod('Spegelarm',(x-.14,t*1.104,2.515),(x+.219,t*1.461,2.503),.026,metal)
                rod('Led',(x+.219,t*1.461,2.503),(x+.219,t*1.461,2.201),.024,dark)
                box('Spegel',(x+.219,t*1.461,2.166),(.127,.202,.443),dark,.047)
            def shield(y,z): return (v.nose(z)+.112,y,z)
            rod('Torkare',shield(.442,1.55),shield(-.241,1.971),.016,dark)
            rod('Torkarblad',shield(-.61,2.251),shield(.177,1.653),.02,dark)
    if thirtyone:
        v.climate(-.27,3.201)
        for t in (-1,1):
            v.wireway(-12.765,-6.571,.794*t,3.239)
            v.wireway(5.858,12.717,.794*t,3.239)
            # M31 har ett steg mellan fönsterbanden vid den insatta mittdelen.
            v.strip('Låggolvslist',-.274,t,.139,7.618,.048,'#1B4D74',.028)
        for x in (-3.227,2.694):
            box('Taklucka',(x,0,3.208),(1.313,.984,.113),steel,.041)
    else:
        for x in (-8.659,-2.899,1.219,7.166):
            for t in (-1,1):
                rod('Bälgledning',(x-.721,t*.632,3.226),(x,t*.598,3.465),.038,dark)
                rod('Bälgledning',(x,t*.598,3.465),(x+.721,t*.632,3.226),.038,dark)
        for x in (-13.176,13.139):
            v.climate(x,3.205)
        for t in (-1,1):
            v.wireway(8.133,12.715,t*.889,3.231)
            v.wireway(-13.007,-9.538,t*.889,3.231)
    x=10.769 if thirtyone else -.313
    box('Ram',(x,0,3.445),(1.823,.893,.118),metal,.032)
    for t in (-1,1):
        for d in (-.64,.64):
            cyl('Isolator',(x+d,t*.349,3.34),.091,.312,'#654D41',n=10)
        for sign in ((-1,1) if thirtyone else (-1,)):
            peak=(x+sign*1.514,t*.386,4.307)
            rod('Saxarm',(x+sign*(.39 if thirtyone else -.681),t*.361,3.488),peak,.047,dark)
            rod('Saxarm',peak,(x,t*.381,5.114),.039,metal)
            cyl('Knäled',peak,.077,.085,dark,(pi/2,0,0),10)
        box('Stöd',(x,t*.376,5.119),(.396,.071,.097),dark,.009)
    for d in (-.146,.146):
        box('Slitskena',(x+d,0,5.173),(.058,1.462,.054),dark,.012)
        for t in (-1,1):
            rod('Ändhorn',(x+d,t*.719,5.159),(x+d,t*.931,5.027),.025,metal)

def gbg_add_series(model,destination='Kålltorp'):
    # Byt destination till Marklandsgatan för M31 i motsatt riktning.
    a=model=='M31'
    gbg_traffic('M29' if a else 'M33B',dict(build=gbg_series,name=model+' · 3 '+destination,dest=destination,
                H=15.05 if a else 14.495,waist=1.406 if a else 1.007,upper=2.555,roof=3.06,
                r=.204 if a else .253,slope=.169 if a else .287,blue='#1685B7' if a else '#539AC2'))
gbg_add_series('M31')
gbg_add_series('M32')

def gbg_m1():
    # Museiutförande efter Ringliniens vagn 15, öppna plattformar i båda ändar.
    start('M1 · 15 Lisebergslinjen')
    cream='#FFECC5'
    linen='#FDF8E4'
    blue='#6DBBD6'
    deep='#235A79'
    black='#19232A'
    iron='#455159'
    ash='#8D958F'
    gold='#DAA442'
    oak='#94552C'
    glass='#254250'
    def wheel(x,t):
        for r,y,d,c in ((.374,.75,.115,iron),(.284,.814,.034,black),(.106,.842,.07,ash)):
            cyl('Hjul',(x,t*y,.374),r,d,c,(pi/2,0,0),8 if globals().get('low') else 24)
        for k in range(5):
            box('Eker',(x,t*.843,.374),(.557,.032,.046),iron,0,(0,k*pi/5,0))
    for x in (-.90,.90):
        for t in (-1,1):
            wheel(x,t)
        cyl('Axel',(x,0,.374),.102,1.73,black,(pi/2,0,0),12)
    box('Ramverk',(0,0,.626),(5.15,1.57,.304),iron,.037)
    box('Vagnsgolv',(0,0,.863),(6.926,1.932,.169),oak,.032)
    # Sänkta fönster för museitrafik sommartid. Långbänkar och lampor syns genom salongen.
    for t in (-1,1):
        box('Sidovägg',(0,t*.951,1.376),(4.803,.082,.991),cream,.012)
        box('Ändvägg',(t*2.381,0,1.389),(.063,1.942,1.048),cream,.021)
        for k in range(5):
            box('Soffribba',(0,t*(.493+.085*k),1.357),(4.57,.078,.043),oak if k%2 else '#BA7546',.011)
            box('Ryggbräda',(0,t*(.834+.011*k),1.454+k*.081),(4.574,.036,.073),oak if k%2 else '#BA7546',.011)
        for x in (-1.953,-.813,.813,1.953):
            box('Soffben',(x,t*.635,1.153),(.068,.307,.402),iron,.016)
            box('Mässingsstång',(x,t*.603,2.751),(.034,.031,.173),gold,.009)
        rod('Handstång',(-2.272,t*.601,2.688),(2.272,t*.601,2.688),.026,gold)
    for x in (-1.52,0,1.52):
        cyl('Lampring',(x,0,2.762),.164,.106,gold,n=16)
        cyl('Lampglas',(x,0,2.654),.128,.126,linen,n=16)
    for j in range(-4,5):
        box('Golvbräda',(0,j*.102,.957),(4.705,.097,.022),oak if j%2 else '#AF7341')
    for t in (-1,1):
        for z,h in ((.179,.136),(.587,.099),(.668,.046)):
            box('Sidobalk',(0,t*.918,z),(4.34,.116,h),iron,.019)
        for x in (-1.945,-.90,.9,1.945):
            box('Stag',(x,t*.914,.374),(.077,.092,.402),iron,.012)
        for x in (-.90,.9):
            box('Lagerbock',(x,t*.931,.377),(.269,.114,.281),ash,.031)
            cyl('Lagerlock',(x,t*1.001,.374),.095,.066,iron,(pi/2,0,0),12)
            for k in range(3):
                box('Bladfjäder',(x,t*.929,.531+.038*k),(.533+.125*k,.146,.028),black)
        box('Nedre list',(0,t*.989,.825),(4.947,.052,.059),ash,.011)
        box('Skyltbalk',(0,t*.995,1.003),(4.829,.035,.317),cream,.009)
        label('15     G Ö T E B O R G S   S P Å R V Ä G A R     15',(0,t*1.021,1.008),.176,black,(pi/2,0,pi if t>0 else 0))
        for x,w in ((-1.446,1.852),(0,.965),(1.446,1.852)):
            box('Dekorfält',(x,t*.994,1.505),(w,.031,.632),blue,.014)
            for sign in (-1,1):
                box('Rand',(x+sign*(w/2-.044),t*1.011,1.505),(.014,.007,.55),linen)
                box('Rand',(x,t*1.011,1.505+sign*.273),(w-.073,.007,.015),linen)
            box('Fönsterbåge',(x,t*.982,2.561),(w-.056,.032,.041),oak)
            box('Överljus',(x,t*.962,2.674),(w-.071,.024,.191),'#354D50')
            for d in (-1,1):
                # Korta veckade textiler vid karmarna.
                for j in range(3):
                    box('Gardinduk',(x+d*(w*.5-.064-j*.032),t*(.918-(j%2)*.021),2.304),(.042,.038,.601-.031*j),'#BDA365' if j%2 else '#E4CC93',.012)
                box('Mässingsband',(x+d*(w*.5-.086),t*.952,2.209),(.116,.024,.031),gold)
        label('15',(0,t*1.019,1.526),.337,'#071A29',(pi/2,0,pi if t>0 else 0))
        for x in (-2.34,-.503,.503,2.34):
            box('Fönsterpost',(x,t*.963,2.359),(.104,.086,1.041),cream,.016)
            box('Beslag',(x,t*1.014,2.331),(.03,.022,1.008),gold)
        for z,h,col in ((1.156,.04,linen),(1.846,.064,cream),(1.90,.044,oak),(2.79,.075,cream)):
            box('Fönsterlist',(0,t*.994,z),(4.936,.069,h),col,.01)
        # Plattformens rundade skärm
        def arc(z,rad):
            pts=[]
            for i in range(13):
                a=(i/12-.5)*pi
                pts.append((t*(3.448+rad*cos(a)*.38),rad*sin(a),z))
            return pts
        for z0,z1,col,rad in ((.762,.928,blue,.99),(.928,1.749,blue,.954),(1.749,1.786,gold,.966)):
            pts=arc(z0,rad)+arc(z0,rad-.056)[::-1]
            verts=pts+[(x,y,z1) for x,y,z in pts]
            faces=[tuple(range(25,-1,-1)),tuple(range(26,52))]+[(i,(i+1)%26,(i+1)%26+26,i+26) for i in range(26)]
            mesh('Frontskärm',verts,faces if t>0 else [tuple(reversed(f)) for f in faces],col)
        for s in (-1,1):
            box('Fotsteg',(t*2.961,s*.999,.563),(.971,.313,.08),iron,.017)
            box('Stegkant',(t*2.961,s*1.141,.599),(.971,.024,.038),ash)
            for k in range(7):
                x=t*(2.498+k*.146)
                rod('Grind',(x,s*.944,.904),(x,s*.944,1.655),.014,black)
            rod('Överliggare',(t*2.417,s*.944,1.663),(t*3.449,s*.944,1.663),.024,gold)
            rod('Takstöd',(t*3.422,s*.954,.817),(t*3.422,s*.954,2.855),.026,iron)
            rod('Fotstegsstöd',(t*2.676,s*.875,.827),(t*2.676,s*1.026,.568),.028,iron)
            # Böjda plåtar kräver tangentiell skylt och en tät mörk ram omkring siffrorna.
            theta=atan(.253)*s
            box('Nummerplåt',(t*3.767,s*.524,1.192),(.032,.356,.309),'#071A29',.014,(0,0,t*theta))
            label('15',(t*3.787,s*.529,1.192),.269,linen,(pi/2,0,t*pi/2+t*theta))
        # Två fotstegsnivåer och ett dekorativt diagonalstag på varje plattform.
        for s in (-1,1):
            box('Stegbräda',(t*2.965,s*1.003,.754),(.926,.161,.044),oak,.009)
            rod('Stegfäste',(t*3.21,s*.892,.826),(t*3.21,s*1.036,.574),.027,black)
            rod('Hörnkonsol',(t*3.422,s*.954,2.444),(t*3.033,s*.954,2.829),.024,gold)
            for j in range(3):
                rod('Fotstegslist',(t*2.514,s*(1.008+j*.056),.61),(t*3.399,s*(1.008+j*.056),.61),.012,ash)
            for j in range(6):
                x=t*(2.488+j*.166)
                box('Träribba',(x,s*.681,.957),(.146,.493,.027),oak if j%2 else '#AE6B3D')
            rod('Handtag',(t*2.509,s*.517,1.725),(t*2.509,s*.517,2.337),.021,gold)
            for z in (1.725,2.337):
                rod('Beslag',(t*2.438,s*.517,z),(t*2.51,s*.517,z),.023,gold)
            box('Stolpsko',(t*3.422,s*.954,1.811),(.079,.081,.114),gold,.015)
        box('Manöverpelare',(t*3.426,0,1.418),(.283,.389,.973),iron,.048)
        cyl('Manöverdon',(t*3.426,0,1.951),.103,.091,gold,n=12)
        rod('Körvev',(t*3.426,0,2.012),(t*3.426,.246,2.012),.027,black)
        for z,col in ((1.217,linen),(1.63,deep)):
            for radius,dist,colour in ((.158,3.876,blue),(.139,3.952,iron),(.112,3.988,col)):
                cyl('Lykta',(t*dist,0,z),radius,.079,colour,(0,pi/2,0),16)
        box('Koppelkonsol',(t*3.381,0,.672),(.147,.164,.323),iron,.017)
        rod('Koppel',(t*3.394,0,.532),(t*3.95,0,.532),.066,black)
        box('Koppeltapp',(t*3.98,0,.532),(.12,.22,.123),gold,.019)
        for s in (-1,1):
            box('Dörrpanel',(t*2.415,s*.755,2.34),(.076,.398,.982),cream,.015)
            box('Sidoruta',(t*2.46,s*.755,2.342),(.032,.309,.801),glass,.013)
        # Manuell bromsvev och rund takarmatur i det öppna förarutrymmet.
        cyl('Bromspedestal',(t*3.269,-t*.622,1.357),.058,.936,black,n=12)
        for i in range(12):
            def ring(q):
                return (t*3.269+.151*cos(q*pi/6),-t*.622+.151*sin(q*pi/6),1.85)
            rod('Bromsratt',ring(i),ring(i+1),.017,gold)
            if not i%4: rod('Eker',ring(i),(t*3.269,-t*.622,1.85),.013,black)
        cyl('Lampring',(t*2.954,0,2.788),.147,.071,gold,n=12)
        cyl('Lampglas',(t*2.954,0,2.729),.117,.064,linen,n=12)
        box('Salongsdörr',(t*2.416,0,1.873),(.071,1.023,1.874),oak,.017)
        box('Dörrglas',(t*2.459,0,2.253),(.033,.913,.904),glass,.012)
        box('Handtag',(t*2.484,.411,1.624),(.063,.044,.284),gold,.017)
    # Dubbelt lanternintak, linjeskyltar och bygel.
    box('Takfot',(0,0,2.877),(7.761,2.119,.116),cream,.043)
    def arch_roof(length,width,z,rise,col):
        for i in range(-7,7):
            y=width*i/7
            t=width*(i+1)/7
            a=z+rise*(1-(i/7)**2)
            b=z+rise*(1-((i+1)/7)**2)
            box('Välvd takplåt',(0,(y+t)*.5,(a+b)*.5),(length,hypot(t-y,b-a)+.006,.046),col,0,(atan2(b-a,t-y),0,0))
    arch_roof(7.741,1.066,2.938,.084,iron)
    box('Lanternin',(0,0,3.124),(5.132,1.246,.331),oak,.026)
    arch_roof(5.436,.755,3.267,.092,ash)
    for t in (-1,1):
        for i in range(-5,6):
            box('Överljus',(i*.449,t*.629,3.126),(.361,.021,.206),glass,.01)
        for x in (-1.948,.0,1.948):
            box('Skyltkonsol',(x,t*.971,3.011),(.061,.164,.128),iron,.012)
        for x in (-1.935,-.933,.933,1.935):
            box('Panelbeslag',(x,t*1.024,1.246),(.071,.018,.028),gold)
        box('Linjeskylt',(0,t*1.019,3.121),(4.259,.075,.257),linen,.033)
        box('Röd rand',(0,t*1.059,3.024),(4.217,.011,.054),'#BA4029')
        label('L I S E B E R G S L I N J E N',(0,t*1.067,3.161),.191,black,(pi/2,0,pi if t>0 else 0))
        box('Ändskylt',(t*3.486,0,3.131),(.079,1.631,.301),linen,.029)
        label('LISEBERG',(t*3.536,0,3.131),.235,black,(pi/2,0,t*pi/2))
        rod('Bygelarm',(0,t*.386,3.499),(-1.702,t*.61,5.123),.028,iron)
        rod('Stag',(0,t*.386,3.499),(-.903,-t*.505,4.384),.014,ash)
        cyl('Fäste',(0,t*.379,3.441),.105,.218,black,n=12)
    def bow(y):
        return (-1.702,y,5.167-.114*y*y)
    for i in range(-5,5):
        rod('Bygel',bow(i*.174),bow((i+1)*.174),.033,black)
gbg_m1()

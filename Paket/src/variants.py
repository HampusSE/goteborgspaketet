# Kompletterande vagnar. Samma profilsystem som transit.py, separata karosser.
def gbg_variant(v):
    model=v.variant['id']
    old=model in ('M25','M28')
    m25=model=='M25'
    H,W=v.H,v.W
    number='559' if m25 else '770'
    blue,white,steel,dark,glass,metal=v.blue,v.ivory,v.steel,v.dark,v.glass,v.metal
    grey='#434C52' if m25 else '#4A535B'
    amber=v.amber
    shell,panel,window,door=v.shell,v.panel,v.window,v.door
    fbox,ftext,symtext=v.fbox,v.ftext,v.symtext
    if old:
        # M25 i 1970-talsutförande och M28 med förhöjd linjeskylt.
        if m25:
            # Öppna hjulhus upp till fönsterbröstningens nedre balk.
            shell(-H,H,.638,1.437,blue)
            shell(-H,-5.052,.237,.638,blue)
            shell(-2.307,2.307,.237,.638,blue)
            shell(5.052,H,.237,.638,blue)
            for x in (-3.68,3.68):
                for s in (-1,1):
                    for d in (-1,1):
                        v.sidepoly('Hjulhusets hörn',s,[(x+d*1.467,.245),(x+d*1.375,.245),(x+d*1.062,.653),(x+d*1.467,.653)],blue,.002)
        else:
            shell(-H,H,.232,1.229,blue)
        shell(-H,H,1.437 if m25 else 1.229,2.822,white)
        v.dome(-H,H,2.822,3.187,grey,.713)
        box('Underrede',(0,0,.397),(13.241,1.294 if m25 else 1.853,.379),dark,.043)
        bogies=[-3.68,3.68]
        for s in (-1,1):
            box('Takränna',(0,s*W,2.794),(13.177,.032,.037),metal)
            box('List',(0,s*W,1.47),(13.292,.017,.041),steel)
            if s<0:
                openings=[(-5.772,1.107),(-1.394,1.538),(5.658,1.506)]
                for x,w in openings:
                    door(x,s,w,fold=x>4 or (not m25 and x>-3))
                panes=[-4.481,-3.023,.117,1.412,2.707,4.002]
                v.sidepoly('Förarruta',s,[(6.448,1.721),(6.725,1.721),(6.55,2.571),(6.442,2.571)],glass,.008)
                for x in (-3.782,2.693):
                    panel('Skyltlist',x,s,1.167,1.795,.544,metal,.003,.021)
                    panel('Vagnsskylt',x,s,1.167,1.727,.476,'#E7D7AE',.017,.017)
                    symtext('L I S E B E R G' if x<0 else 'GÖTEBORG',x,s,1.186,.201,'#833C2B')
            else:
                panes=[-5.927+i*1.315 for i in range(10)]
            for i,x in enumerate(panes):
                w=1.153
                panel('Gummilist',x,s,2.109,w,.996,dark,.003,.084)
                panel('Fönster',x,s,2.109,w-.069,.923,glass,.018,.059)
                panel('Övre ruta',x,s,2.446,w-.095,.21,v.sky,.032,.048)
                v.strip('Fönsterbräda',x,s,1.653,w-.065,.031,steel,.037)
                v.strip('Underkant',x,s,1.752,w-.084,.063,'#2A4149',.033)
                if i%2==0 or not m25:
                    panel('Spröjs',x,s,2.322 if m25 else 2.118,w-.062,.033,steel,.045,.009)
            for x in bogies:
                if m25:
                    # Tidiga M25 hade tydliga hjulhus under karossidorna.
                    box('Boggibalk',(x,s*.923,.49),(2.272,.156,.167),dark,.032)
                    box('Skyddsplåt',(x,s*.856,.572),(2.396,.238,.076),grey,.027)
                    for d in (-.853,.853):
                        cyl('Hjulcentrum',(x+d,s*.877,.33),.175,.029,metal,(pi/2,0,0),12)
                        cyl('Axelbox',(x+d,s*.939,.33),.08,.044,dark,(pi/2,0,0),10)
                    box('Boggifjäder',(x,s*1.044,.446),(1.618,.032,.081),grey)
                else:
                    panel('Plåtskarv',x,s,.476,2.609,.448,'#176896',.003,.016)
                    panel('Boggiinklädnad',x,s,.476,2.567,.429,blue,.018,.013)
                    panel('Handtag',x,s,.613,.137,.03,steel,.031,.009)
            if m25:
                symtext(number,.533,s,1.058,.251,'#071A29',.008)
            else:
                v.depot_plate(.533,s,1.058,number)
            for x in (-5.172,-2.323,-.387,1.687,3.911):
                v.strip('Plåtfog',x,s,.791,.011,.323,'#3A6381',.018)
            for x in (-6.473,6.476):
                v.strip('Reflex',x,s,1.213,.072,.054,amber,.031)
            if m25:
                for x in bogies:
                    for d in (-.857,.857):
                        cyl('Lagertapp',(x+d,s*.971,.33),.039,.021,steel,(pi/2,0,0),10)
                    for j in range(3):
                        box('Bladfjäder',(x,s*1.069,.238+j*.051),(.686+j*.15,.041,.023),metal)
                    for d in (-.639,.639):
                        box('Fjäderfäste',(x+d,s*1.064,.412),(.05,.057,.255),steel)
            else:
                for x in bogies:
                    for d in (-.946,.946):
                        v.strip('Kåplås',x+d,s,.369,.081,.035,steel,.037)
                for k in range(6):
                    v.strip('Kylluft',.633,s,.291+.057*k,1.282,.026,'#0C4967',.024)
            if s<0:
                panel('Linjebricka',4.237,s,1.223,.871,.251,dark,.019,.016)
                symtext('3  Kålltorp',4.237,s,1.223,.149,white)
        for s in (-1,1):
            v.old_front(s,white)
            if m25:
                ftext(number,s,0,1.217,.271,'#071A29')
                for t in (-1,1):
                    fbox('Lampinfästning',s,t*.874,1.521,.089,.054,metal,.027,.023)
                    fbox('Blinkers',s,t*.874,1.521,.064,.037,amber,.018,.042)
            else:
                fbox('Nummerplåt',s,-s*.75,1.053,.498,.227,'#0F4471',.024,.016)
                ftext(number,s,-.75,1.053,.212,white,.032)
                for t in (-1,1):
                    fbox('Kromkåpa',s,t*.778,.539,.381,.036,steel,.051,.056)
            for t in (-1,1):
                fbox('Rutlist',s,t*.529,1.562,.938,.026,steel,.033,.051)
                fbox('Koppelskydd',s,t*.542,.316,.076,.323,blue,.116,.053)
            lamps=[(0,.831,.174)] if m25 else [(0,.935,.176),(-.713,.732,.117),(.713,.732,.117)]
            for y,z,r in lamps:
                for d,rad,col in ((.034,r,metal),(.081,r*.801,dark),(.113,r*.693,white if s>0 else v.red)):
                    cyl('Strålkastare',(s*(H+d),y,z),rad,.049,col,(0,pi/2,0),16)
            for j in range(3 if m25 else 2):
                fbox('Stötfångare',s,0,.408+j*.071,2.063,.052,metal if m25 else blue,.101,.047,.016)
            fbox('Urtag',s,0,.308,.974,.187,dark,.04,.027)
            if s<0:
                for t in (-1,1):
                    for z,col in ((1.362,amber),(1.209,v.red)):
                        fbox('Slutljus',s,t*.77,z,.123,.082,col,.041,.046)
            rod('Dragstång',(s*H,0,.347),(s*(H+.39),0,.347),.079,dark)
            box('Koppel',(s*(H+.414),0,.347),(.104,.381,.228),'#D69A41',.024)
        for x in (-5.893,-1.276,.276,1.918,3.516,5.509):
            box('Takventil',(x,0,3.199),(.349,.687,.087),grey,.04)
        for t in (-1,1):
            v.wireway(-1.713,5.306,.407*t,3.226)
        if m25:
            for x in (-5.117,4.491):
                box('Taklucka',(x,0,3.192),(.682,.885,.061),steel,.026)
                for q in (-.233,.233):
                    box('Handtag',(x+q,0,3.231),(.06,.262,.041),metal,.012)
        else:
            for x in (-5.069,2.764):
                v.climate(x,3.201)
        p=-3.429
    for x in bogies:
        for i in (-1,1):
            cyl('Axel',(x+i*.851,0,.322),.083,1.562,dark,(pi/2,0,0),12)
            for t in (-1,1):
                cyl('Hjul',(x+i*.851,t*.75,.322),.322,.12,metal,(pi/2,0,0),8 if globals().get('low') else 24)
    for t in (-1,1):
        xm=v.nose(2.56)
        rod('Backspegelarm',(xm-.134,t*1.031,2.517),(xm+.253,t*1.466,2.533),.024,metal)
        rod('Stöd',(xm+.253,t*1.466,2.533),(xm+.253,t*1.466,2.189),.017,dark)
        box('Spegel',(xm+.253,t*1.466,2.172),(.134,.203,.379),dark,.043)
    z=3.401
    box('Ram',(p,0,z),(1.857,1.016,.103),metal,.028)
    for t in (-1,1):
        for d in (-.662,.662):
            cyl('Isolator',(p+d,t*.391,z-.147),.084,.317,'#674B3E',n=10)
        for sign in (-1,1):
            peak=(p+sign*1.409,t*.378,4.316)
            rod('Arm',(p+sign*.39,t*.37,z+.032),peak,.045,dark)
            rod('Överarm',peak,(p,t*.376,5.114),.036,metal)
            cyl('Led',peak,.073,.085,dark,(pi/2,0,0),10)
        box('Stöd',(p,t*.376,5.119),(.396,.071,.097),dark,.009)
    for d in (-.146,.146):
        box('Slitskena',(p+d,0,5.173),(.058,1.462,.054),dark,.012)
        for t in (-1,1):
            rod('Ändhorn',(p+d,t*.719,5.159),(p+d,t*.931,5.027),.025,metal)

def gbg_new_series(model):
    old=model in ('M25','M28')
    long=model=='M34'
    gbg_traffic('M29' if old else 'M33B',dict(build=gbg_variant,id=model,name=model+(' · 11 Saltholmen' if long else ' · 3 Kålltorp'),
            H=7.1 if old else 22.5 if long else 16.5,waist=1.437 if model=='M25' else 1.229 if old else 1.18,
            upper=2.822 if old else 2.61,roof=3.012 if old else 3.14,r=.308 if old else .41,
            slope=.134 if old else .204,blue='#689AB4' if model=='M25' else '#287BA7' if old else '#1473AA'))
for additional_type in ('M25','M28','M33A','M34'):
    gbg_new_series(additional_type)

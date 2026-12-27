# Hisingsbron • förenklad älvdel i stängt läge. Z=0 vatten, körbana Z=14.40.
start('Hisingsbron')
ivory='#EDECE4';silver='#A9B0B1';road='#505761';night='#273844';ice='#ACC9D1'
def deck(x,y,z,w,d,h,c):
    box('Arpeggio',(x,y,z),(w,d,h),c)
def leg(x,y,z,u,w,t,r):
    # Inre kanten mot lyftspannet är närmast lodrät. Konsolen över
    # linföringen sticker ut, medan yttersidan lutar in mot farleden.
    sign=1 if x>0 else -1
    def level(h,inside,outside,depth):
        center=sign*(inside+outside)/2
        return [(center+i*(outside-inside)/2,y+j*depth,h) for i,j in [(-1,-1),(1,-1),(1,1),(-1,1)]]
    sections=[level(z,22.58,25.81,1.67),level(4.58,22.58,26.67,1.85),level(11.87,22.58,29.79,2.2),level(14.14,22.58,29.4,2.18),level(24.6,22.58,27.38,1.75),level(24.63,21.98,27.38,1.75),level(u,21.98,25.82,1.44)]
    for a,b in zip(sections,sections[1:]):mesh('Pylon',a+b,cf,ivory)
    for k in (-1,1):
        deck(sign*22.48,y+.73*k,18.3,.21,.23,12.58,night)
        deck(sign*22.57,y+.73*k,24.49,1.19,.33,.32,silver)
        deck(sign*22.27,y+.73*k,14.18,.5,.49,2.11,silver)
for a,b in [(-220,-22.3),(-22.2,22.2),(22.3,220)]:
    w=b-a;x=(a+b)/2
    deck(x,0,13.07,w,38.94,2.14,'#B3B7B6')
    deck(x,0,14.26,w,39.8,.28,road)
    deck(x,0,14.407,w,7.24,.014,'#65686D')
    for s in (-1,1):
        for dy in (-.75,.75):deck(x,s*1.72+dy,14.432,w,.079,.045,'#BFBFB8')
        deck(x,s*3.8,14.438,w,.36,.076,ivory)
        deck(x,s*15.22,14.49,w,8.05,.18,'#8C8D8D')
        deck(x,s*13.16,14.59,w,3.54,.02,'#444A50')
        deck(x,s*19.58,13.74,w,.63,1.71,ivory)
        for y in [11.27,19.39]:
            if y>19 and abs(x)>22:
                direction=1 if x>0 else -1
                for l,r in [(22.3,72),(86,220)]:
                    deck(direction*(l+r)/2,s*y,15.77,r-l,.135,.11,ivory)
                    for h in (15.04,15.39):
                        deck(direction*(l+r)/2,s*y,h,r-l,.066,.059,silver)
                if not low:
                    for k in range(24,219,3):
                        if not 72<k<86:deck(k*direction,s*y,15.18,.081,.131,1.32,silver)
                continue
            deck(x,s*y,15.77,w,.135,.11,ivory)
            deck(x,s*y,15.29,w,.062,.827,'#788E94')
            if not low:
                for i in range(floor(w/3)):deck(a+1.6+i*3,s*y,15.18,.081,.131,1.32,silver)
for s in (-1,1):
    for x in range(-216,220,6):deck(x,s*7.52,14.414,3.02,.148,.023,ivory)
    for x in range(-208,209,26):
        if not x:continue
        cyl('Kontaktstolpe',(x,s*3.82,18),.103,7.24,night,n=7)
        rod('Bärarm',(x,s*3.82,19.95),(x,s*1.66,19.95),.066,night)
        deck(x,s*4.68,21.58,.42,2.23,.14,silver)
    rod('Kontaktledning',(-220,s*1.72,19.64),(220,s*1.72,19.64),.034,night)
    for x in [68,125,183]:
        deck(s*x,0,11.43,4,36,1.26,ivory)
        for y in [-12,0,12]:
            cyl('Pelare',(s*x,y,4.11),1.33,8.22,'#AAA69E',n=16)
            for t in [-1,1]:
                rod('Betonggren',(s*x,y,7.16),(s*x,y+t*3.14,10.91),.972,'#B3AEA3')
            cyl('Fundament',(s*x,y,.54),2.37,1.08,silver,n=12)
    # Mellan pylonerna finns en låg förbindelse och fritt utrymme
    # upp till lyftspannets balk, ingen massiv mur i hela brons bredd.
    deck(s*25.8,0,10.98,6.79,39.16,2.01,ivory)
    deck(s*25.8,0,1.3,7.17,43,1.55,'#847E77')
    deck(s*25.8,0,2.29,6.71,43,.49,'#B3ADA2')
    for sy in (-1,1):
        deck(s*25.8,sy*20.16,.91,9.41,6.65,1.82,'#918D87')
        deck(s*25.8,sy*18.18,5.81,5.7,3.54,8.44,ivory)
        for k in range(5):
            cyl("Kabeltrumma",(s*22.38,sy*(1.67+k*3.54),11.14),.52,.11,night,(0,pi/2,0),n=10)
        for xx in (22.66,28.96):
            for h in (2.99,3.57): deck(s*xx,sy*9.1,h,.079,18.16,.082,silver)
            for k in range(8): deck(s*xx,sy*(1.23+2.35*k),3.05,.08,.08,1.11,night)

    for t in [-1,1]:
        y=t*21.18
        leg(s*25.8,y,1.2,35,3.29,2.71,1.58)

        # Släta triangulära fasetter under körbanans utsprång.
        for k in range(8):
            deck(s*(21.9+k*1.05),t*23.63,1.18,.88,.25,1.98,'#3D4447')
        deck(s*23.9,t*21.18,35.04,3.8,2.86,.114,silver)
        deck(s*30.81,t*10.88,15.41,.63,.61,2.02,night)
        for dz in [0,.38]:cyl('Ljus',(s*30.48,t*10.88,15.77+dz),.13,.052,'#B73829',(0,pi/2,0),8)
        deck(s*31.15,t*11.13,18.72,.126,.15,8.45,ivory)
        for i in range(5):deck(s*31.15,t*11.13,15.53+1.52*i,.152,.173,.54,'#AB372B')

# Utsiktsplatser med bänkar och räcken utanför cykelbanan.
for s in (-1,1):
    for t in (-1,1):
        x,y=s*79,t*21.3
        deck(x,y,14.14,14,4.27,.88,ivory)
        deck(x,y,14.596,13.89,4.15,.048,'#989592')
        deck(x,23.4*t,15.78,14.12,.15,.13,ivory)
        for h in (15.02,15.39):deck(x,23.4*t,h,14.1,.078,.071,silver)
        for k in range(8):deck(x-7+2*k,t*23.4,15.16,.093,.092,1.25,ivory)
        for j in (-1,1):
            for h in (15.02,15.39,15.78):deck(x+j*7,t*21.38,h,.116,4.04,.103,ivory)
            for k in range(6):
                deck(x+j*3,t*(22.18+.105*k),15.086,4.46,.092,.094,'#997451')
            for k in (-1,1):
                deck(x+j*3+k*1.6,t*22.44,14.83,.21,.54,.42,night)
        # Ledverk och fendrar vid lyftspannet.
        deck(s*21.91,t*21.33,1.42,.39,11.31,1.69,'#514C44')
        for k in range(9):
            deck(s*21.66,t*(16.2+k*1.25),1.45,.21,.55,2.31,night)
        deck(s*25.8,t*23.13,7.23,1.41,.4,1.33,night)
        cyl('Farledsljus',(s*25.8,t*23.41,7.23),.38,.26,'#D83729' if s*t>0 else '#15A967',(pi/2,0,0),12)
    # Kraftiga tvärbalkar under körbanan och avgränsning av gång- och cykelbanor.
    for side in (-1,1):
        deck(s*121.15,side*14.96,14.61,197.7,.12,.028,ivory)
        deck(s*121.15,side*11.54,14.61,197.7,.1,.028,ivory)
    if not low:
        for i in range(-218,219,4):
            deck(i,s*13.21,14.62,1.09,.088,.019,ivory)
        for i in range(-214,219,11):
            deck(i,s*11,12.57,.54,15.51,1.55,silver)
        for x in range(-208,209,26):
            if x:
                rod("Stag",(x,s*3.82,20.76),(x,s*2.39,19.95),.038,silver)
                cyl("Isolator",(x,s*1.72,19.78),.081,.31,night,n=7)
                deck(x,s*5.25,21.47,.38,.84,.075,'#FFE9BF')

# Ledverkens långa armar, vinklade ändar och fristående förankringar.
# Placering uppskattad från strandbilder, ingen navigationsreferens.
for s in (-1,1):
    for t in (-1,1):
        for k in range(2):
            x=s*(21.91+1.24*k)
            deck(x,38.12*t,1.05,.88,22.29,1.37,'#8E8B7E')
            box("Fendertimmer",(x+s*2.39,t*55.25,1.05),(.88,13.07,1.39),'#827E70',rot=(0,0,-s*t*.375))
            for z,c in ((1.79,ivory),(1.17,'#984F45')):
                deck(x,38.12*t,z,.92,22.36,.16,c)
        for u in (27.5,39.4,49.29,60.9):
            x=22.47 if u<51 else 27.01
            cyl('Förankring',(s*x,t*u,1.13),1.38,2.26,'#7D807A',n=12)
            cyl('Markeringsstolpe',(s*x,t*u,2.73),.16,1.04,ivory,n=8)
        # Diagonal under sidospannet och vikt ram mot pylon.
        for a,b in ((29.2,68),(68,125),(125,183),(183,220)):
            pr=[(s*x,t*y,z) for x in (a,b) for y,z in ((15.64,11.98),(19.78,12.92),(19.81,14.18),(15.64,14.19))]
            faces=[(0,4,5,1),(1,5,6,2),(2,6,7,3),(3,7,4,0),(0,1,2,3),(4,7,6,5)]
            mesh('Sidobalk',pr,faces if s*t<0 else [f[::-1] for f in faces],ivory)
        # Signalportaler vid lyftdelen.
        x=s*34.54
        rod('Signalstolpe',(x,t*11.06,14.51),(x,t*11.06,21.33),.134,night)
        for h in (20.6,21.26):
            deck(x,t*5.49,h,.13,11.18,.125,night)
        for k in range(8):
            rod('Stålstag',(x,t*(k*1.36),20.57),(x,t*(k*1.36+1.35),21.26),.052,night)
        for y in (5.66,9.48):
            deck(x,t*y,20.18,.22,.89,.73,night)
            cyl('Ljus',(x+s*.141,t*y,20.18),.161,.078,'#B33731',(0,pi/2,0),n=10)

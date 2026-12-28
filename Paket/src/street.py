"""Moduler för ett göteborgskt gaturum. Byggnaderna är fria gestaltningar."""
from random import Random
r=Random(414)
iron='#283c40';steel='#667779';brass='#CF963D';oak='#9A5434';cream='#F1E4C5'
glass=['#354954','#405A64','#61757B','#364C59','#547483']
def wall(tag,pts,y1,y2,col):
    n=len(pts)
    mesh(tag,[(x,y,z) for y in [y1,y2] for x,z in pts],[tuple(range(n)),tuple(reversed(range(n,2*n)))]+[(i,i+n,(i+1)%n+n,(i+1)%n) for i in range(n)],col)
def B(x,y,z,w,d,h,c,b=0,a=0):
    box('Detalj',(x,y,z),(w,d,h),c,b,(a,0,0))
for kind,(name,plank,trim,stone,shop,sign) in enumerate([
    ('Landshövdingehus · Haga','#D8A457','#753F30','#BA8061','#265049','KAFFE & BRÖD'),
    ('Landshövdingehus · Majorna','#86A499','#395652','#D4C0A2','#8F4939','BOKHANDEL')]):
    start(name)
    B(0,0,1.9,16,10,3.8,stone)
    B(0,0,7.05,16,10,6.5,plank)
    B(0,0,.2,16.02,10.08,.4,'#73675d')
    for s in [-1,1]:
        def facade(x,y,z,w,d,h,c):
            B(x,s*(5+y),z,w,d,h,c)
        for k in range(1,11):
            facade(0,.005,.35+k*.305,16,.014,.026,'#8C7969')
        for k in range(1,33):
            facade(0,.007,3.83+k*.19,16,.018,.019,'#AE763D' if not kind else '#627F72')
        for z,h in [(3.68,.22),(3.86,.074),(6.9,.16),(10,.17),(10.2,.22)]:
            facade(0,.075,z,16,.21,h,cream)
        for x in [-7.87,7.87,-2.14,2.14]:
            facade(x,.064,6.92,.17,.13,6.08,cream)
        for x in [-6.65,-4.05,-1.34,1.34,4.05,6.65]:
            for z in [2,5.35,8.52]:
                if z==2 and s<0:continue
                facade(x,.062,z,1.63,.13,2.22,trim)
                facade(x,.13,z,1.49,.065,2.08,cream)
                facade(x,.175,z,1.29,.045,1.89,r.choice(glass))
                facade(x,.215,z,.063,.05,1.93,cream)
                for dy in ([-.35,.35] if not kind else [.34]):
                    facade(x,.215,z+dy,1.34,.05,.058,cream)
                facade(x,.17,z-1.08,1.78,.31,.095,cream)
                facade(x,.137,z+1.14,1.85,.29,.12,cream)
                if z>3 and not kind:
                    for m in (-.6,.6):facade(x+m,.147,z+1.26,.14,.21,.17,trim)
        for x in [-7.56,7.56]:
            facade(x,.195,5.09,.135,.14,9.98,trim)
            for z in [1,3.4,6.5,9.5]:facade(x,.2,z,.17,.17,.055,iron)
        angle=atan2(2.94,5.34)
        B(0,s*2.67,11.73,16,6.12,.18,'#994D35' if not kind else '#495558',0,-s*angle)
        for j in range(1,16):
            B(0,s*j*.334,13.3-.184*j,16,.055,.06,'#B76040' if not kind else '#59686C')
        B(0,s*5.31,10.23,16,.17,.186,iron)
        for j in range(-7,8):facade(j,.105,9.93,.115,.39,.3,cream)
    for side in (-1,1):
        x=side*8.002
        mesh('Gavel',[(x,-5.22,10.22),(x,5.22,10.22),(x,0,13.21)],[(0,1,2) if side>0 else (2,1,0)],plank)
        for i in range(29):
            y=(i-14)*.34
            h=2.79-abs(y)*.547
            B(x,y,10.25+h/2,.021,.036,h,trim)
        for i in range(12):
            B(x,0,.37+.302*i,.025,9.98,.023,'#987560')
        for z in [3.78,6.99,10.19]:
            B(x,0,z,.023,10,.126,cream)
        if not low:
            for i in range(31):
                z=3.925+i*.192
                B(x,0,z,.025,9.961,.018,'#B5864D' if not kind else '#627F72')
        # A small attic light in each timber gable.
        B(x,0,11.44,.035,1.064,1.07,cream)
        B(x,0,11.44,.04,.852,.862,glass[0])
        for a,b in [(.94,.066),(.068,.92)]:B(x,0,11.44,.045,a,b,cream)
    if not kind:
        # Hagas fria kortsida. Låt det mesta av hörnets panel vara synlig mellan fönstren.
        for j,y in enumerate((-3.75,-1.25,1.25,3.75)):
            for storey,z in enumerate((2.02,5.51,8.74)):
                B(8.037,y,z,.106,1.67,2.356,cream)
                B(8.104,y,z,.046,1.502,2.18,trim)
                B(8.131,y,z,.022,1.372,2.028,glass[(j+storey*2)%len(glass)])
                B(8.159,y,z,.042,.053,2.121,cream)
                B(8.157,y,z+.386,.037,1.45,.069,cream)
                B(8.092,y,z-1.216,.347,1.912,.126,cream,.014)
                if not low:
                    B(8.148,y,z+.796,.02,1.354,.387,'#75929A')
                    B(8.137,y,z+1.215,.201,1.836,.094,cream)
                    for dy in (-.533,.533):
                        B(8.117,y+dy,z-1.346,.234,.128,.139,trim)
        for y in (-2.462,2.462):
            box('Markis',(8.524,y,3.446),(1.142,4.741,.074),shop,0,(0,.24,0))
            B(9.042,y,3.211,.062,4.741,.201,shop)
            B(9.082,y,3.163,.031,4.741,.022,cream)
            for dy in (-2.17,2.17):
                rod('Markisstöd',(8.05,y+dy,3.054),(9.05,y+dy,3.275),.027,iron)
        for y in (-4.884,4.884):
            B(8.056,y,5.337,.136,.168,9.792,cream)
    for x in (-5.35,3.88):
        B(x,.68,13.3,.93,.84,2.26,'#934E3B')
        B(x,.68,14.4,1.14,1.03,.22,'#604442')
        for xx in [-.24,.24]:cyl('Rökkanal',(x+xx,.68,14.68),.15,.42,iron,n=8)
    for x in ([-5.37,0,5.37] if not kind else [-5.37,5.37]):
        B(x,-2.4,12.05,1.96,2.16,1.63,trim)
        B(x,-3.49,12,1.47,.05,1.36,cream)
        B(x,-3.53,12,1.27,.05,1.14,r.choice(glass))
        B(x,-3.56,12,.052,.04,1.15,cream)
        B(x,-2.45,12.91,2.18,2.48,.14,iron)
    if kind:
        # Projecting gable above the two central balconies.
        wall('Trägavel',[(-2.39,10.1),(2.39,10.1),(1.72,12.61),(0,13.53),(-1.72,12.61)],-5.22,-.96,plank)
        for s in [-1,1]:
            for a,b in [((0,13.57),(1.8*s,12.67)),((1.8*s,12.67),(2.51*s,10.16))]:
                dx=b[0]-a[0];dz=b[1]-a[1]
                box('Takplåt',((a[0]+b[0])/2,-3.06,(a[1]+b[1])/2),(hypot(dx,dz)+.11,4.91,.158),'#414C51',0,(0,-atan2(dz,dx),0))
            for j in range(11):
                x=s*(.098+j*.186)
                h=(3.24-abs(x)*.5 if abs(x)<1.76 else 2.44-(abs(x)-1.76)*3.66)
                B(x,-5.236,10.16+h*.5,.047,.065,h,'#547D70')
        B(0,-5.29,11.86,1.34,.138,.96,cream)
        B(0,-5.373,11.86,1.154,.063,.76,glass[0])
        B(0,-5.41,11.86,.074,.04,.76,cream)
        for z in [4.1,7.26]:
            B(0,-5.804,z,4.37,1.65,.18,'#727572')
            for x in [-2.1,2.1]:
                B(x,-5.81,z+.64,.078,1.58,1.075,trim)
                B(x,-5.82,z+1.22,.109,1.64,.1,cream)
            for i in range(30):
                B(-2.1+i*.145,-6.61,z+.632,.11,.087,1.14,plank)
            B(0,-6.61,z+1.24,4.38,.157,.129,cream)
    # Contrasting brick courses and vertical wood below the upper lights.
    for side in [-1,1]:
        for x in [-6.65,-4.05,-1.34,1.34,4.05,6.65]:
            for j in range(-4,5):
                for z in [4.037,7.125,9.817]:
                    B(x+j*.18,side*5.038,z,.056,.055,.287,cream if kind else '#BD8449')
        for x in [-7.935,-7.55,7.935,7.55]:
            for j in range(10):
                B(x,side*5.048,.54+j*.312,.126,.084,.269,'#9F6542' if j%3 else '#D6AF7C')
    for x in [-4.26,4.26]:
        B(x,-5.09,1.74,6.36,.2,3.48,shop)
        for t in [-2,0,2]:
            B(x+t,-5.21,1.68,1.86,.075,2.17,'#243C43')
            B(x+t,-5.27,2.24,1.93,.073,.063,brass)
            B(x+t,-5.23,.38,1.85,.09,.27,trim)
        label(sign if x<0 else ('BÖCKER & KARTOR' if kind else 'KONDITORI'),(x,-5.209,3.16),.485,cream)
        if x<0:
            for j in range(19):
                clr=shop if j%2==0 else cream
                B(x+(j-9)*.34,-5.87,2.71,.34,1.43,.045,clr,0,.29)
                B(x+(j-9)*.34,-6.55,2.43,.34,.06,.19,clr)
    B(0,-5.1,1.63,1.86,.22,3.26,trim)
    for x in [-.4,.4]:
        B(x,-5.24,1.95,.68,.07,1.72,glass[0])
        B(x,-5.25,.64,.65,.085,.64,shop)
        B(x*.32,-5.3,1.43,.041,.09,.32,brass)
    B(0,-5.35,.081,2,.77,.162,'#988877')
    label('17' if kind else '23',(0,-5.22,3.026),.345,cream)

    # Entrélyktor, snickerier, blomlådor och varor bakom skyltfönstren.
    for sign_x in (-1,1):
        x=sign_x*.845
        box('Konsol',(x,-5.45,2.52),(.065,.55,.075),iron)
        cyl('Lyktglas',(x,-5.68,2.31),.114,.344,'#FDD997',n=8)
        for z in [2.13,2.5]:cyl('Lyktram',(x,-5.68,z),.14,.055,iron,n=8)
        for z in [1.32,2.57]:
            for dx in [-.58,.58]:cyl('Beslag',(dx,-5.312,z),.025,.064,brass,(pi/2,0,0),8)
        for k in range(13):
            x=4.26*sign_x+(k-6)*.382
            h=.21+(k%4)*.042
            B(x,-5.279,.695+h*.5,.34,.047,h,['#9F704A','#754134','#B68E5A','#896049'][k%4] if not kind else ['#CF9C49','#93473F','#5E8670','#D7BC89'][k%4])
            B(x,-5.31,.8,.254,.015,.022,cream)
        for dx in [-2,0,2]:
            B(4.26*sign_x+dx,-5.34,.66,1.96,.28,.09,shop)
    for x in (-6.65,1.34,6.65) if not kind else (-4.05,4.05):
        B(x,-5.389,4.458,1.38,.36,.25,trim)
        B(x,-5.402,4.58,1.445,.383,.059,cream)
        for i in range(-4,5):
            xx=x+i*.14
            sphere('Blad',(xx,-5.397,4.61),(.115,.118,.112),'#48663A')
            if not low:sphere('Blomma',(xx,-5.47,4.70+sin(i)*.047),(.065,.064,.071),'#D56951' if i%2 else '#F4CC97')
    if not low:
        for x in [-6.65,-4.05,-1.34,1.34,4.05,6.65]:
            for z in [5.35,8.52]:
                for t in (-1,1):
                    B(x+t*.56,-5.205,z+.20,.094,.012,1.37,'#9EA499' if kind else '#B8AB90')
        for side in (-1,1):
            for i in range(39):
                x=(i-19)*.408
                rod('Takskarv',(x,0,13.314),(x,side*5.287,10.418),.024,'#BD7047' if not kind else '#637278')

start('Spårgata · 12 m')
B(0,0,-.139,12,3.4,.24,'#696A69')
for s in [-1,1]:
    B(0,s*.75,-.044,12,.065,.088,'#99A0A1')
    B(0,s*.688,-.025,12,.055,.027,'#252D32')
    B(0,s*1.63,-.01,12,.139,.014,'#B4AEA0')
for i in range(24):
    for j in range(5):B(-5.75+i*.5,(j-2)*.247,-.021,.487,.234,.026,r.choice(['#777876','#80817D','#6D716D','#8B8880']))

for s in [-1,1]:
    for j in range(12):
        B(-5.5+j,s*1.18,-.019,.992,.716,.017,['#76756D','#787973','#797A76'][j%3])
    for x in (-4.5,4.5):
        B(x,s*1.159,-.008,.486,.46,.012,iron)
        for j in range(9):B(x-.197+.049*j,s*1.159,.001,.02,.427,.011,steel)
    for x in (-5.85,5.85):
        B(x,s*.75,.003,.085,.066,.007,'#505A5D')

start('Kontaktledning · 24 m')
cyl('Mast',(0,1.9,3.15),.087,6.3,iron,n=10)
cyl('Sockel',(0,1.9,.38),.164,.76,iron,n=12)
rod('Bärarm',(0,1.9,5.67),(0,-.48,5.67),.046,steel)
rod('Stag',(0,1.9,6.14),(0,-.36,5.67),.025,steel)
rod('Hängtråd',(0,0,5.67),(0,0,5.22),.021,iron)
rod('Kontakttråd',(-12,0,5.215),(12,0,5.215),.015,'#5E4737')
for y in [1.32,1.39,1.46,1.53]:
    cyl('Isolator',(0,y,5.67),.112,.045,'#4A3526',(pi/2,0,0),10)

cyl('Fläns',(0,1.9,.059),.265,.118,iron,n=16)
for k in range(8):
    a=tau*k/8
    cyl('Bult',(.211*cos(a),1.9+.211*sin(a),.141),.028,.051,steel,n=6)
for z in [.71,.81,4.78,5.68,6.14,6.32]:cyl('Mastband',(0,1.9,z),.12,.071,steel,n=10)
for x in [-12,12]:
    rod('Bärlina',(x,0,5.357),(0,0,5.653),.011,steel)
    for j in [.22,.5,.75]:
        rod('Hängtråd',(x*j,0,5.215),(x*j,0,5.653-j*.296),.0095,iron)
B(0,1.799,1.775,.177,.045,.243,iron)
label('24',(0,1.773,1.78),.112,cream)

start('Trottoar · 12 m')
B(0,0,-.106,12,4,.162,'#756E64')
for i in range(12):
    B(-5.5+i,-1.88,-.062,.992,.24,.124,'#969189')
    for j in range(6):B(-5.5+i,-1.44+j*.625,-.015,.989,.614,.03,r.choice(['#BEB7AB','#B9B2A7','#C2BBB1','#ADA89F']))

for k in range(20):
    B(-5.7+k*.6,-1.429,.005,.593,.307,.009,'#D6C9A1')
    for j in range(4):B(-5.7+k*.6,-1.523+j*.064,.014,.579,.028,.009,'#E8DCBD')
# Brunnslock, infälld sarg och räfflor
cyl('Gjutjärn',(2.54,.47,.006),.348,.011,iron,n=32)
cyl('Gjutjärn',(2.54,.47,.013),.317,.013,steel,n=32)
cyl('Gjutjärn',(2.54,.47,.022),.286,.011,iron,n=32)
for i in range(-6,7):B(2.54,.47+.04*i,.03,2*sqrt(.273**2-(.04*i)**2),.017,.009,steel)

start('Hållplats · Kålltorp')
blue='#15467B'
cyl('Stolpe',(0,0,1.63),.047,3.26,steel,n=12)
B(0,0,2.88,1.04,.115,.82,blue,.041)
for s in (-1,1):
    def txt(v,z,x,size,c):
        label(v,(-s*x,s*.069,z),size,c,(pi/2,0,pi if s==1 else 0))
    txt('Kålltorp',3.09,0,.207,'#FFFFFF')
    B(s*.31,s*.061,2.717,.292,.012,.293,'#163965')
    txt('3',2.716,-.31,.27,'#FFFFFF');txt('Spårvagn',2.73,.114,.116,'#FFFFFF')
    B(0,s*.078,1.52,.47,.08,.707,iron)
    B(0,s*.123,1.52,.407,.022,.625,'#ECEBDE')
    B(0,s*.136,1.769,.4,.013,.105,blue)
    def info(text,x,z,sz,clr=iron):
        label(text,(-s*x,s*.148,z),sz,clr,(pi/2,0,pi if s==1 else 0))
    info('3   Marklandsgatan',0,1.767,.038,'#FFFFFF')
    info('Via',-.106,1.662,.046,blue)
    B(s*.15,s*.138,1.473,.012,.008,.314,blue)
    for i,stop in enumerate(['Kålltorp','Centrum','Majorna','Marklandsgatan']):
        z=1.589-i*.092
        cyl('Hållplats',(-s*(-.15),s*.148,z),.017,.012,blue,(pi/2,0,0),10)
        info(stop,.021,z,.035)
    for dx in [-.45,.45]:
        for z in [3.205,2.55]:cyl('Bult',(dx,s*.067,z),.014,.016,steel,(pi/2,0,0),6)
for z in [.136,1.284,1.804,2.478,3.318]:cyl('Mastband',(0,0,z),.069,.062,steel,n=12)
cyl('Fot',(0,0,.065),.142,.13,iron,n=12)
cyl('Topp',(0,0,3.30),.078,.07,iron,n=12)
start('Parkbänk · Ribbor')
for x in (-.72,.72):
    for y in (-.214,.214):
        rod('Ben',(x,y,0),(x,y*.8,.423),.039,iron)
    B(x,0,.382,.08,.588,.088,iron)
    rod('Rygg',(x,.21,.38),(x,.32,.94),.034,iron)
for i in range(5):B(0,-.215+i*.106,.455,1.91,.094,.069,oak,.014)
for i in range(3):B(0,.221+i*.026,.652+.118*i,1.91,.061,.099,oak,.014,-.21)

for x in [-.72,.72]:
    for y in [-.214,.214]:
        box('Fot',(x,y,.019),(.148,.124,.038),iron,.015)
        for t in [-.052,.052]:cyl('Bult',(x+t,y,.046),.014,.025,steel,n=6)
    for j in range(5):cyl('Nit',(x,-.215+j*.106,.493),.016,.01,brass,n=8)
    for j in range(3):cyl('Nit',(x,.18+j*.026,.652+.118*j),.015,.028,brass,(pi/2-.21,0,0),8)
    rod('Armstöd',(x,-.174,.482),(x,-.174,.681),.023,iron)
    rod('Armstöd',(x,-.174,.681),(x,.272,.681),.026,iron)
    box('Trä',(x,-.026,.71),(.077,.347,.045),oak,.015)
rod('Stag',(-.72,0,.349),(.72,0,.349),.027,iron)

start('Gatlykta · Gjutjärn')
for z,rad,h in [(.29,.146,.58),(.64,.093,.19),(2.2,.057,3.11),(3.62,.109,.17),(3.81,.16,.12),(4.34,.338,.075),(4.54,.052,.15)]:
    cyl('Stolpe',(0,0,z),rad,h,iron,n=12)
cyl('Glas',(0,0,4.08),.238,.48,'#FFEAB3',n=6)
for i in range(6):
    a=tau*i/6
    rod('Spröjs',(.238*cos(a),.238*sin(a),3.83),(.25*cos(a),.25*sin(a),4.34),.018,iron)
    mesh('Huv',[(.34*cos(t),.34*sin(t),4.37) for t in (a,a+tau/6)]+[(0,0,4.54)],[(0,1,2)],iron)

for z,rad in [(.058,.214),(.137,.183),(.551,.161),(.74,.124),(.84,.106),(3.477,.084),(3.727,.152),(4.533,.09)]:
    cyl('Gjutjärnsring',(0,0,z),rad,.067,iron,n=16)
for j in range(12):
    a=tau*j/12
    rod('Kannelering',(.143*cos(a),.143*sin(a),.14),(.143*cos(a),.143*sin(a),.55),.012,steel)
    if j%2==0:
        rod('Stag',(.155*cos(a),.155*sin(a),3.825),(.246*cos(a),.246*sin(a),4.328),.011,iron)
        rod('Stag',(.155*cos(a),.155*sin(a),3.81),(.086*cos(a),.086*sin(a),3.62),.017,iron)
sphere('Brons',(0,0,4.64),(.049,.049,.075),brass)

start('Lind · Sommar')
cyl('Stam',(0,0,1.9),.164,3.8,'#64503E',n=9)
for i in range(11):
    a=i*2.4;t=i/11
    x,y=1.38*cos(a)*(1-t*.7),1.38*sin(a)*(1-t*.7)
    z=3.5+t*3.1
    rod('Gren',(0,0,2.1+t*1.68),(x,y,z),.075,'#685543')
    for j in range(3):
        sphere('Löv',(x+r.uniform(-.6,.6),y+r.uniform(-.6,.6),z+r.uniform(-.33,.33)),(1.05,1.06,1.26),r.choice(['#5C7937','#829B44','#93A752','#667E3D','#70934B']))

for i in range(8):
    a=tau*i/8
    rod('Rot',(.081*cos(a),.081*sin(a),.43),(.308*cos(a),.308*sin(a),.054),.059,'#624836')
if not low:
    leafs=Random(87)
    for i in range(138):
        h=leafs.uniform(-1,1);a=i*2.4
        rho=sqrt(1-h*h)*(2.1-.44*h)
        center=Vector((rho*cos(a),rho*sin(a),4.88+2.22*h))
        size=leafs.uniform(.198,.433)
        sphere('Löv',center,(size*1.17,size,size*1.12),leafs.choice(['#537434','#66863F','#728F44','#96AE58','#94A242']))
        if i%5==1:rod('Gren',(0,0,3.15+h*.69),center,.028,'#634934')

start('Kajpollare')
B(0,0,.054,.63,.46,.108,iron,.043)
for x in [-.145,.145]:
    cyl('Pollare',(x,0,.243),.106,.36,iron,n=12)
    cyl('Kant',(x,0,.42),.134,.057,'#C58C3E',n=12)

for x in [-.259,.259]:
    for y in [-.172,.172]:
        cyl('Bricka',(x,y,.117),.032,.021,steel,n=12)
        cyl('Bult',(x,y,.142),.022,.032,iron,n=6)
for x in [-.145,.145]:
    for z in [.137,.368]:cyl('Ring',(x,0,z),.121,.034,'#38494C',n=16)
    cyl('Gjutjärn',(x,0,.456),.109,.021,iron,n=16)

start('Livboj · Kaj')
cyl('Fäste',(0,.12,.87),.049,1.74,steel,n=10)
for i in range(32):
    a,b=tau*i/32,tau*(i+1)/32
    n=5 if low else 8
    mesh('Boj',[((.322+.072*cos(tau*j/n))*cos(t),.072*sin(tau*j/n),1.29+(.322+.072*cos(tau*j/n))*sin(t)) for t in (a,b) for j in range(n)],[(j,(j+1)%n,n+(j+1)%n,n+j) for j in range(n)],cream if i%8 in (0,7) else '#F46621')
    rod('Lina',(.432*cos(a),0,1.29+.432*sin(a)),(.432*cos(b),0,1.29+.432*sin(b)),.013,cream)
    if i%8==0:rod('Band',(.31*cos(a),0,1.29+.31*sin(a)),(.432*cos(a),0,1.29+.432*sin(a)),.021,cream)

B(0,.12,.038,.291,.196,.076,iron,.015)
for x in [-.107,.107]:cyl('Bult',(x,.12,.092),.017,.038,steel,n=6)
for x in [-.24,.24]:
    rod('Krok',(0,.112,1.013),(x,.083,1.013),.02,iron)
    rod('Krok',(x,.083,1.013),(x,-.102,1.013),.02,iron)
    rod('Krok',(x,-.102,1.013),(x,-.102,1.134),.018,iron)
B(0,.072,1.831,.464,.051,.23,'#A6261F',.016)
label('SOS 112',(0,.041,1.831),.102,'#FFFFFF')

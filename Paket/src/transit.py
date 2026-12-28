# Göteborgspaketet | Kollektivtrafik. Längder i meter, front +X.
def _gbg_traffic(kind, variant=None):
    old, bus = kind == 'M29', kind == '17'
    modern = not old and not bus
    start(variant['name'] if variant else {'M29':'M29 · 3 Kålltorp','M33B':'M33B · 3 Kålltorp','17':'Buss 17 · Östra Sjukhuset'}[kind])
    blue = '#0882AD' if bus else ('#167CAF' if old else '#1473AA')
    ivory = '#F8F3DE' if old else '#F4F4EB'
    dark, gasket, steel, metal = '#10191F','#192329','#9CA9AE','#4D5C65'
    glass, sky = '#203C4A','#405F6B'
    yellow, amber, white, red = '#FFCC28','#FF9429','#FFF8E3','#F33A35'
    mint,cyan = '#72D2A2','#16A0BB'
    H = 9.35 if bus else 7.1 if old else 16.5
    W = 1.275 if bus else 1.325
    base = .268 if bus else .245 if old else .115
    waist = .894 if bus else 1.402 if old else 1.18
    upper = 2.853 if bus else 2.716 if old else 2.61
    roof = 3.053 if bus else 2.846 if old else 3.14
    r = .193 if bus else .306 if old else .41
    slope = .058 if bus else .146 if old else .204
    if variant:
        H,waist,upper,roof,r,slope,blue=(variant[key] for key in ('H','waist','upper','roof','r','slope','blue'))
    model=(variant or {}).get('id',kind)
    flex=model in ('M33A','M33B','M34') and not (variant and 'id' not in variant)
    if flex:
        # Blått och varmt vitt efter SGS-proverna i Västtrafiks färgschema.
        blue,ivory,glass,sky='#1387B9','#F9F3E2','#24363B','#53666B'
        waist,upper,roof=.626,2.658,3.088
        base=.237
        slope=.211
        r=.271
    series = variant and variant['name'][:3] in ('M31','M32')
    def incline(s):
        return 0 if bus and s<0 else .024 if series and s<0 and old else .203 if series and s<0 else slope
    def nose(z,s=1):
        if flex:
            # Främre stötkanten bryter ut nedanför den lutande vindrutan.
            return H-(.041 if z<.235 else 0)-max(0,z-.626)*(.235 if s==1 or model=='M33B' else .191)-max(0,min(.188,(z-.626)*.57))

        return H - incline(s)*max(0,z-waist)
    def shell(a,b,lo,hi,col,trim0=0,trim1=0):
        # Elliptiska hörn och lutande frontruta. Parametrarna a,b avgränsar varje vagnsdel.
        v=[]
        for z,trim in ((lo,trim0),(hi,trim1)):
            for sx,sy in ((1,1),(-1,1),(-1,-1),(1,-1)):
                x=b if sx==1 else a
                end=abs(x)==H
                if end: x=sx*nose(z,sx)
                rad=r if end else .085
                for i in range(7):
                    ang=(i if sx==sy else 6-i)*pi/12
                    v.append((x+sx*(-trim-rad+rad*cos(ang)),sy*(W-trim-rad+rad*sin(ang)),z))
        faces=[tuple(range(27,-1,-1)),tuple(range(28,56))]
        faces.extend((j,(j+1)%28,(j+1)%28+28,j+28) for j in range(28))
        mesh('Vagnskorg',v,faces,col)
    def dome(a,b,start_z,end_z,col,fall=.509):
        # Elliptiskt, välvt tak över de äldre vagnarnas rundade gavlar.
        last_h,last_inset=start_z,0
        for k in range(1,7):
            angle=k*pi/12
            curr_h=start_z+(end_z-start_z)*sin(angle)
            inset=fall*(1-cos(angle))
            shell(a,b,last_h,curr_h,col,last_inset,inset)
            last_h,last_inset=curr_h,inset
    def old_front(s,bright):
        # Delade, förskjutna vindrutor med rundade hörn och en svagt sned stolpe.
        for t in (-1,1):
            for inset,col,d in ((0,dark,.023),(.043,glass,.032)):
                x0=.026+inset
                x1=1.061-inset
                z0=1.668+inset
                z1=2.531-inset
                pts=[(x0+.067,z0),(x1-.151,z0),(x1-.093,z0+.034),(x1-.064,z0+.119),(x1,z1-.121),(x1-.028,z1-.034),(x1-.088,z1),(x0+.076,z1),(x0,z1-.063),(x0,z0+.057)]
                shield('Vindruta' if inset else 'Rutgummi',s,[(u*t,z) for u,z in pts],col,d)
            shield('Reflex',s,[(u*t,z) for u,z in ((.086,2.388),(.986,2.344),(.985,2.421),(.941,2.474),(.122,2.474),(.086,2.44))],sky,.038)
            if s>0:
                def pt(y,z): return (s*(nose(z,s)+.055),y,z)
                rod('Arm',pt(t*.347,2.578),pt(t*.477,2.029),.014,dark)
                rod('Torkarblad',pt(t*.329,1.738),pt(t*.659,2.365),.018,dark)
        # Linjenummerboxen följer takkronan. Ställningen går in i den välvda plåten.
        box('Skyltkapsling',(s*6.732,0,2.708),(.494,1.321,.343),bright,.056)
        box('Skyltglas',(s*6.993,0,2.707),(.043,1.234,.261),dark,.018)
        label('Kålltorp',(s*7.018,0,2.712),.229,white,(pi/2,0,s*pi/2))
        box('Nummerhus',(s*6.637,0,3.027),(.666,.768,.496),bright,.091)
        box('Linjefält',(s*6.981,0,3.037),(.041,.596,.352),'#144579',.017)
        label('3',(s*7.007,0,3.034),.379,white,(pi/2,0,s*pi/2))
    def panel(name,x,s,z,w,h,col,d=.012,rad=.075,dep=.012):
        # Plan ruta med konstant hörnradie även i tunna ramar.
        rad=min(rad,h*.49,w*.49)
        pts=[]
        for i,(u,v) in enumerate(((1,1),(-1,1),(-1,-1),(1,-1))):
            for j in range(3):
                ang=(i+j/2)*pi/2
                pts.append((x+(w/2-rad)*u+rad*cos(ang), z+(h/2-rad)*v+rad*sin(ang)))
        verts=[(px,s*(W+d+t),pz) for t in (0,dep) for px,pz in pts]
        faces=[tuple(range(11,-1,-1)),tuple(range(12,24))]+[(i,(i+1)%12,(i+1)%12+12,i+12) for i in range(12)]
        mesh(name,verts,[tuple(reversed(f)) for f in faces] if s>0 else faces,col)
    def symtext(txt,x,s,z,size,col,d=.05):
        label(txt,(x,s*(W+d),z),size,col,(pi/2,0,pi if s==1 else 0))
    def sidepoly(name,s,points,col,d=.007):
        verts=[(x,s*(W+d+t),z) for t in (0,.005) for x,z in points]
        n=len(points)
        faces=[tuple(range(n-1,-1,-1)),tuple(range(n,n*2))]+[(i,(i+1)%n,(i+1)%n+n,i+n) for i in range(n)]
        area=sum(points[i-1][0]*p[1]-p[0]*points[i-1][1] for i,p in enumerate(points))
        mesh(name,verts,[tuple(reversed(f)) for f in faces] if area*s>0 else faces,col)
    def shield(name,s,outline,color,offset=.032):
        # Lutande polygon på nosen i lokal koordinat (horisontellt, höjd).
        pts=[(s*(nose(z,s)+offset),s*y,z) for y,z in outline]
        area=sum(outline[i-1][0]*p[1]-p[0]*outline[i-1][1] for i,p in enumerate(outline))
        mesh(name,pts,[tuple(range(len(pts))) if area>0 else tuple(reversed(range(len(pts))))],color)
    def fbox(name,s,y,z,w,h,col,depth=.03,d=.018,bevel=.01):
        tilt=atan(incline(s)) if z>waist else 0
        box(name,(s*(nose(z,s)+d),y,z),(depth,w,h/cos(tilt)),col,bevel,(0,-s*tilt,0))
    def ftext(txt,s,y,z,size,col,d=.005):
        tilt=atan(incline(s)) if z>waist else 0
        label(txt,(s*(nose(z,s)+d),s*y,z),size,col,(pi/2-tilt,0,s*pi/2))
    # Tunna, plana detaljer på sidoplåtar och glas. Lokalt X är vagnens längd.
    def strip(name,x,s,z,w,h,col,d=.027):
        y=s*(W+d)
        pts=[(x+u*w*.5,y,z+t*h*.5) for u,t in ((-1,-1),(1,-1),(1,1),(-1,1))]
        mesh(name,pts,[(0,1,2,3) if s<0 else (3,2,1,0)],col)
    def depot_plate(x,s,z,num,w=.518):
        strip('Nummerfält',x,s,z,w,.229,'#0F4471',.047)
        symtext(num,x,s,z,.203,white,.049)
    def climate(x,z):
        box('Servicelucka',(x,0,z),(1.212,1.05,.076),steel,.034)
        box('Upphöjd ram',(x,0,z+.046),(1.126,.942,.041),metal,.018)
        for i in range(-4,5):
            box('Luftspalt',(x+i*.121,0,z+.073),(.064,.795,.017),gasket)
    def wireway(x0,x1,y,z):
        for d in (-.053,.053):
            rod('Matarkabel',(x0,y+d,z),(x1,y+d,z),.023,gasket)
        for x in (x0,(x0+x1)/2,x1):
            box('Kabelklammer',(x,y,z-.033),(.107,.171,.124),steel,.013)
    def window(x,s,w,index,display=False):
        z0=1.722 if old else 1.367 if modern else 1.137
        z1=2.584 if old else 2.563 if modern else 2.599
        h=z1-z0
        z=(z1+z0)/2
        panel('Fönsterlist',x,s,z,w,h,gasket,.003,.11)
        panel('Isolerruta',x,s,z,w-.075,h-.085,glass if index%3 else '#2E4246',.016,.085)
        panel('Himmelsreflex',x,s,z1-.16,w-.09,.21,sky,.029,.08,.004)
        if (old and index%2==0) or (not old and index%3==1):
            bar=z1-.31 if not old else z+.01
            panel('Öppningslist',x,s,bar,w-.035,.039,steel if old else dark,.035,.01)
            if old:
                panel('Lufthake',x,s,z1-.1,.13,.025,steel,.047,.01)
        # Fönstrets nederkant fångar den mörkare kupén och överkanten ljusare himmel.
        if w>.694:
            for t in (-1,1):
                X=x+t*w*.221
                strip('Sittplats bakom glas',X,s,z0+.165,w*.273,.138,'#23383D',.032)
                strip('Stolsrygg',X,s,z0+.241,w*.223,.031,'#334B51',.032)
        if not display:
            # Överkant i reflekterat dagsljus och svag nedre list i tonat glas.
            strip('Invändig list',x,s,z0+.087,w-.151,.032,'#516976',.031)
            if index%3==0:
                strip('Nödöppning',x-w*.31,s,z1-.161,.112,.088,'#236A5E',.036)
                strip('Nödmärke',x-w*.31,s,z1-.161,.067,.017,white,.038)
        if display:
            panel('Sidodisplay',x,s,z1-.2,w-.05,.31,dark,.049,.022)
            symtext('17  Östra Sjukhuset' if bus else '3   Kålltorp',x,s,z1-.2,min(.226,w/(9.44 if bus else 6.43)),amber,.064)
    def door(x,s,w,single=False,fold=False,accessible=False):
        bottom=.311 if flex else base+.11
        top=2.62 if old or bus else 2.586 if flex else 2.47
        z=(top+bottom)/2
        n=1 if single else 4 if fold else 2
        panel('Dörrportal',x,s,z,w,top-bottom,dark,.004,.03)
        for i in range(n):
            gap=(w-.055)/n
            X=x+(i-(n-1)*.5)*gap
            panel('Dörrblad',X,s,z,gap-.022,top-bottom-.05,blue if old else gasket,.017,.025)
            for l,u in [(bottom+.608 if old else bottom+.22,1.474 if old else 1.22),(1.578 if old else 1.32,top-.10)] if fold or not old or (kind=='M29' and variant is None and x<-4) else [(1.48,top-.12)]:
                panel('Dörrgummi',X,s,(l+u)/2,gap-.102,u-l,dark,.031,.072)
                panel('Dörrglas',X,s,(l+u)/2,gap-.136,u-l-.045,glass,.045,.055)
            if not old:
                panel('Ledstång',X+(-1 if i else 1)*gap*.29,s,1.45,.025,1.46,amber if bus else yellow,.06,.012)
                panel('Säkerhetsmarkering',X,s,top-.087,gap-.065,.032,amber if bus else white,.059,.009)
            if fold:
                strip('Dörrbeslag',X,s,.52,min(.216,gap-.08),.043,dark,.061)
            if old:
                strip('Blanklist',X,s,bottom+.116,gap-.051,.058,steel,.036)
                for q in (bottom+.183,top-.168):
                    strip('Gångjärn',X-gap*.399,s,q,.033,.122,metal,.062)
                if not fold:
                    strip('Låspanel',X+gap*.337,s,1.299,.054,.215,metal,.035)
            else:
                for j in range(3):
                    strip('Kontrastmarkering',X+(j-1)*gap*.194,s,1.343,.049,.03,white,.075)
                strip('Dörrautomatik',X,s,top-.041,gap-.109,.021,metal,.061)
        if accessible:
            for t in (-1,1):
                strip('Orange folielist',x+t*.049,s,z,.051,top-bottom-.124,'#F78D1A',.087)
                strip('Orange överkant',x+t*w*.245,s,top-.092,w*.427,.057,'#F78D1A',.087)
        if not old:
            strip('Trampskydd',x,s,bottom+.093,w-.08,.103,metal,.058)
            for k in (-1,1):
                strip('Säkerhetskant',x+k*(w/2-.022),s,bottom+.391,.026,.606,'#EAA626',.063)
            box('Instegsljus',(x,s*(W+.041),top+.046),(.311,.068,.071),gasket,.012)
            strip('Lins',x,s,top+.043,.223,.032,'#F9EFCA',.078)
        elif not (variant and variant.get('id') in ('M25','M28')):
            box('Dörrmekanism',(x,s*(W+.032),top+.035),(w+.038,.061,.061),metal,.014)
        panel('Insteg',x,s,bottom,w,.049,yellow if old else steel,.03,.008,.045)
        if variant and variant.get('id') in ('M25','M28'):
            return
        for radius,col in ((.067,dark),(.044,'#66D083')):
            cyl('Dörrknapp',(x+w/2-.055,s*(W+.088-radius*.26),1.16),radius,.028,col,(pi/2,0,0))
    if variant or flex:
        from types import SimpleNamespace
        return (gbg_flexity if flex else variant['build'])(SimpleNamespace(**locals()))
    if old:
        segments=[(-H,H)]
        axles=[-4.58,-2.81,2.81,4.58]
        joints=[]
    else:
        segments=[(-H,-1.98),(-1.06,H)]
        joints=[-1.52]
        axles=[-5.94,.37,6.53]
    for a,b in segments:
        L=b-a
        mid=(a+b)/2
        box('Underrede',(mid,0,.33),(L-.48,W*1.6,.32),dark,.07)
        shell(a,b,base,waist,blue)
        shell(a,b,waist,upper,ivory if old else dark)
        if old:
            shell(a,b,upper,roof,ivory)
            dome(a,b,roof,3.218,'#666F73',.684)
        else:
            shell(a,b,upper,roof,'#142A38')
            dome(a,b,roof,3.211,'#243C46',.334)
        for s in (-1,1):
            box('Tröskellist',(mid,s*(W+.005),base+.036),(L-2*r,.01,.054),metal,.004)
            if old:
                box('Kromlist',(mid,s*(W+.008),1.51),(L-.72,.015,.045),steel,.005)
                box('Takränna',(mid,s*(W+.012),2.85),(L-1.06,.025,.039),metal,.008)
            if bus:
                panel('Ljusblå sarg',mid,s,.511,L-.49,.438,cyan if a>-5 else blue,.001,.02,.004)
                strip('Mörkt band',mid,s,.909,L-.526,.361,'#131C20',.008)
                strip('Takdekor',mid,s,2.966,L-1.021,.096,cyan,.008)
                strip('Fönstergummi',mid,s,2.782,L-.772,.034,'#4B6065',.008)
                for wx in axles:
                    if a<wx<b:
                        sidepoly('Hjulhus',s,[(wx+.614*cos(i*pi/20),.495+.614*sin(i*pi/20)) for i in range(21)]+[(wx-.614,.29),(wx+.614,.29)],dark,.014)
                        # Övre halvcirkel med distinkt skärmkant
                        sidepoly('Skärmbreddare',s,[(wx+rad*cos(i*pi/20),.495+rad*sin(i*pi/20)) for rad,seq in ((.663,range(21)),(.592,range(20,-1,-1))) for i in seq],mint if wx>5 else blue,.054)
            if not old:
                for k in range(4):
                    x=mid+(k-1.5)*(L-2.8)/4
                    panel('Sidomarkör',x,s,.506,.102,.049,amber,.023,.021)
        if not old:
            # Batteritaken på en elledbuss bildar långa släta kåpor.
            begin=a+.652
            finish=b-1.794
            box('Batterikåpa',((begin+finish)/2,0,3.224),(finish-begin,2.224,.216),'#254554',.087)
            for s in (-1,1):
                box('Skyddssarg',((begin+finish)/2,s*1.042,3.249),(finish-begin,.128,.213),'#166F91',.042)
                for k in range(4):
                    box('Ventilationsgaller',((begin+finish)/2,s*.915,3.25+k*.019),(finish-begin-.522,.021,.022),metal)
            for j in range(4):
                x=begin+(finish-begin)*(.125+.25*j)
                box('Taklucka',(x,0,3.343),((finish-begin)*.238,1.81,.035),'#405E69',.017)
    for x in joints:
        box('Led',(x,0,1.68),(.96,2*W-.25,2.95),dark,.1)
        for i in range(-5,6):
            box('Bälgveck',(x+i*.079,0,1.69),(.046,2*W-.092,3.03),'#495258',.021)
    for x in axles:
        for s in (-1,1):
            if bus:
                for rad,offset,depth,col in ((.495,-.13,.34,dark),(.438,.04,.027,'#263039'),(.304,.062,.032,steel),(.246,.079,.025,metal),(.166,.092,.063,steel),(.103,.13,.028,metal)):
                    cyl('Busshjul',(x,s*(W+offset),.495),rad,depth,col,(pi/2,0,0),8 if globals().get('low') else 24)
                for i in range(10):
                    ang=i*2*pi/10
                    cyl('Fälghål',(x+.214*cos(ang),s*(W+.098),.495+.214*sin(ang)),.032,.016,dark,(pi/2,0,0),12)
                    cyl('Hjulmutter',(x+.128*cos(ang),s*(W+.133),.495+.128*sin(ang)),.013,.018,steel,(pi/2,0,0),8)
            else:
                cyl('Löphjul',(x,.75*s,.316),.316,.124,metal,(pi/2,0,0),8 if globals().get('low') else 24)
                cyl('Hjulnav',(x,.841*s,.316),.153,.076,dark,(pi/2,0,0))
        if not bus:
            cyl('Axel',(x,0,.316),.084,1.52,dark,(pi/2,0,0))
    for s in (-1,1):
        if old:
            openings=[(-5.498,.853),(-1.191,1.588),(5.597,1.633)] if s<0 else []
            spans=[(-6.519,-5.931),(-5.019,-2.115),(-.329,4.665)] if s<0 else [(-6.452,4.522),(4.554,6.334)]
            for x,w in openings:
                door(x,s,w,fold=x>4)
            for l,u in spans:
                count=max(1,round((u-l)/1.31))
                for i in range(count):
                    w=(u-l)/count
                    if w>.50: window(l+w*(i+.5),s,w-.122,i)
            if s<0:
                sidepoly('Förarruta',s,[(6.448,1.737),(6.781,1.737),(6.578,2.516),(6.449,2.516)],glass,.008)
            for x in (-4.183,3.763):
                panel('Servicelucka',x,s,.52,1.56,.54,'#0B5B8E',.007,.036)
                panel('Luckplåt',x,s,.52,1.525,.505,blue,.020,.03)
                panel('Luckhandtag',x,s,.702,.15,.036,steel,.034,.012)
            panel('Destinationsskylt',4.003,s,1.30,1.2,.23,dark,.01,.06)
            symtext('3   Kålltorp',4.003,s,1.30,.165,amber,.034)
            depot_plate(.409,s,.847,'834')
            # M29 har utanpåliggande list och serviceluckor längs nederdelen.
            for x in (-2.667,.603,2.218):
                strip('Plåtfog',x,s,.524,.014,.581,'#124C70',.018)
            for x in (-3.377,2.137):
                for i in range(5):
                    strip('Kylluft',x,s,.374+i*.061,.857,.025,'#153F5C',.018)
            for x in (-6.441,6.451):
                strip('Sidoreflex',x,s,1.222,.135,.071,amber,.066)
            strip('Linjebrickans kant',4.003,s,1.442,1.175,.021,steel,.026)
            for x in (-3.588,2.004):
                panel('Reklamram',x,s,1.205,2.57,.553,metal,.014,.026)
                panel('Affisch',x,s,1.205,2.49,.491,'#0A3847' if x<0 else '#974535',.029,.025)
                symtext('FIKA I HAGA' if x<0 else 'GÖTEBORG',x,s,1.227,.254,ivory,.044)
                strip('Affischdekor',x,s,1.069,1.809,.017,'#D6BE81',.045)
                for q in (-1,1):
                    strip('Fästbleck',x+q*1.173,s,1.235,.043,.134,steel,.047)
        if bus:
            sidepoly('Mintfält',s,[(5.146,.297),(5.358,.739),(5.76,.741),(5.931,1.074),(6.189,1.228),(6.715,1.228),(6.978,1.02),(7.509,.294)],mint,.011)
            sidepoly('Dekorband',s,[(5.301,2.948),(5.835,3.052),(6.608,3.055),(7.603,3.011),(8.887,2.934),(8.942,2.823),(7.544,2.901),(6.239,2.938),(5.681,2.891)],mint,.017)
            sidepoly('Grått snedstreck',s,[(5.341,2.89),(5.879,2.89),(7.241,1.26),(7.094,1.26)],'#70808A',.041)
            strip('Mintgrön A-stolpe',8.904,s,1.743,.117,2.192,mint,.017)
            if s<0:
                for x in (-8.19,-3.25,4.49,8.11):
                    door(x,s,1.27,accessible=(x==4.49))
                spans=[(-7.49,-3.97,2),(-2.56,-2.1,1),(-.90,3.78,3),(5.20,7.39,1)]
            else:
                spans=[(-8.99,-2.12,4),(-.91,5.07,4),(5.17,7.27,1),(7.39,8.97,1)]
            for l,u,count in spans:
                w=(u-l)/count
                for i in range(count):
                    window(l+w*(i+.5),s,w-.068,i,l>5 and l<6)
            if s<0:
                strip('Nummerplåt',7.291,s,.625,.301,.149,'#13334A',.063)
                symtext('2348',7.291,s,.625,.111,white,.066)
            for j in range(6):
                panel('Kylluft',-7.12,s,.41+j*.067,.562,.029,metal,.033,.01)
            # Skärmkant, sidobelysning och luckor för bussens teknikutrymmen.
            for x in (-4.615,-3.981,1.464,2.614,3.407):
                strip('Plåtfog',x,s,.589,.016,.556,'#17779B',.011)
            for x in (-4.293,2.036,3.019):
                strip('Lucklås',x,s,.778,.131,.036,metal,.015)
            for x in (-8.822,-2.116,-.739,3.771,8.894):
                strip('Sidolampa',x,s,2.979,.109,.043,amber,.007)
            if s<0:
                for i in range(3):
                    cyl('Tillgänglighet',(5.34+i*.154,s*(W+.04),1.00),.055,.019,blue if i<2 else amber,(pi/2,0,0))
    if bus:
        for x in (-4.169,1.042):
            climate(x,3.394)
        for x in axles:
            for t in (-1,1):
                box('Stänkskydd',(x-.619,t*1.166,.275),(.049,.274,.344),gasket,.014)
                strip('Navmarkering',x,t,.495,.094,.035,steel,.148)
    if old:
        wireway(-1.728,4.929,.459,3.269)
        wireway(-1.728,4.929,-.459,3.269)
        for x in (-4.936,3.587):
            box('Taklucka',(x,0,3.237),(1.018,.697,.059),steel,.024)
            for t in (-1,1):
                box('Luckgångjärn',(x+t*.347,-.344,3.269),(.149,.067,.052),metal,.014)
    # Fronter, linjeskyltar, lampor och koppel
    for s in (-1,1):
        rear=s<0 and not modern
        tint=red if s<0 else white
        if bus and rear:
            # Elbussens akter utan förbränningsmotorns stora luftgaller.
            shield('Svart bakparti',s,[(-1.106,2.964),(1.106,2.964),(1.098,1.176),(.969,1.041),(.782,.991),(-.782,.991),(-.969,1.041),(-1.098,1.176)],dark,.019)
            shield('Bakruta',s,[(-.982,2.555),(.982,2.555),(.982,1.446),(.829,1.313),(-.829,1.313),(-.982,1.446)],glass,.026)
            shield('Bakrutereflex',s,[(-.98,2.55),(.98,2.55),(.98,2.27),(-.98,2.066)],sky,.031)
            fbox('Bakre skylt',s,0,2.729,.557,.324,'#080F17',d=.039)
            ftext('17',s,0,2.729,.317,amber,.063)
            fbox('Bromsljus',s,0,2.982,.793,.048,red,d=.036)
            fbox('Infattning',s,0,1.16,.183,.081,gasket,d=.044)
            cyl('Kamera',(-H-.071,0,1.16),.03,.024,sky,(0,pi/2,0),12)
            for t in (-1,1):
                def fin(n,points,c,d):
                    shield(n,s,[(t*y,z) for y,z in points],c,d)
                fin('Karossida',[(.676,.368),(1.099,.384),(1.11,1.206),(.984,1.068),(.774,.991)],blue,.027)
                fin('Bakljussarg',[(.807,.456),(.919,.493),(1.034,.561),(1.073,.624),(1.073,.979),(1.048,1.023),(.917,1.116),(.822,1.029),(.807,.966)],dark,.044)
                fin('LED',[(.828,.493),(.865,.511),(.879,.948),(.99,1.038),(.926,1.092),(.852,1.021),(.828,.967)],red,.055)
                fin('Baklykta',[(.892,.524),(.931,.545),(.943,.878),(1.037,.948),(1.037,.999),(.914,.914),(.899,.887)],red,.055)
                fin('Backljus',[(.956,.564),(1.015,.602),(1.036,.644),(1.036,.897),(.962,.842)],white,.056)
                fbox('Reflex',s,t*.851,.374,.219,.039,red,.02,.119)
                fbox('Markör',s,t*.971,2.849,.132,.032,red,.022,.042)
            fbox('Baklucka',s,0,.751,1.553,.5,cyan,.033,.031,.013)
            fbox('Skarv',s,0,.542,1.503,.028,'#176886',.012,.052)
            fbox('Handtag',s,0,.831,.241,.052,dark,.031,.052)
            fbox('Registreringsskylt',s,0,.645,.488,.123,white,d=.068)
            ftext('GBG 017',s,0,.645,.101,dark,.088)
            fbox('Nummerplåt',s,.49,.764,.279,.147,'#103D56',.016,.054)
            ftext('2348',s,-.49,.764,.111,white,.071)
        elif old:
            old_front(s,ivory)
        else:
            # Panoramaformad svart vindruteram och neddragen lyktsarg.
            shield('Rutgummi',s,[(-1.101,2.926),(-.758,2.982),(0,3.012),(.758,2.982),(1.101,2.926),(1.089,1.163),(1.031,1.033),(.873,.953),(.621,.907),(-.621,.907),(-.873,.953),(-1.031,1.033),(-1.089,1.163)],dark,.016)
            for t in (-1,1):
                shield('Hörnfält',s,[(t*y,z) for y,z in ((1.037,1.194),(1.093,1.3),(1.104,2.675),(1.054,2.539))],glass,.021)
            shield('Grön takdekor',s,[(-1.109,2.935),(-.982,2.909),(-.963,2.989),(-1.091,3.032)],mint,.037)
            shield('Vindruta',s,[(-1.067,2.503),(1.067,2.503),(1.032,1.301),(.851,1.172),(-.851,1.172),(-1.032,1.301)],glass,.023)
            shield('Glasreflex',s,[(-1.066,2.489),(1.066,2.489),(1.057,2.105),(-1.052,2.322)],sky,.031)
            for y in (-.591,-.474,-.357):
                cyl('Symbolram',(nose(1.038)+.039,y,1.038),.053,.017,white,(0,pi/2,0),12)
                cyl('Symbolfält',(nose(1.038)+.051,y,1.038),.047,.015,'#184776',(0,pi/2,0),12)
                cyl('Huvud',(nose(1.038)+.062,y,1.06),.011,.011,white,(0,pi/2,0),8)
                fbox('Kropp',s,y,1.025,.018,.036,white,.009,.062)
            fbox('LED-skylt',s,0,2.726,2.016,.366,dark,.037,.039)
            ftext('17',s,-.802,2.713,.329,amber,.069)
            ftext('Östra Sjukhuset',s,.186,2.728,.213,amber,.069)
            for t in (-1,1):
                def windshield(y,z):
                    return (s*(nose(z,s)+.052),y,z)
                rod('Torkararm',windshield(t*.911,1.126),windshield(t*.421,1.384),.014,gasket)
                rod('Torkarblad',windshield(t*.832,1.361),windshield(t*.038,1.428),.023,dark)
        if not rear:
            for t in (-1,1):
                x=s*nose(2.48,s)
                rod('Spegelarm',(x-.15*s,t*1.135,2.49),(x+.233*s,t*1.486,2.52),.023,metal)
                rod('Spegelarm',(x+.233*s,t*1.486,2.52),(x+.233*s,t*1.486,2.27),.019,dark)
                box('Backspegel',(x+.233*s,t*1.486,2.18),(.135,.214,.403),dark,.06)
                box('Spegelglas',(x+.161*s,t*1.486,2.18),(.017,.175,.365),sky,.008)
                if bus:
                    for z,h in ((2.166,.216),(2.064,.045)):
                        box('Spegelreflex',(x+.308,t*1.486,z),(.017,.051 if h>.051 else .146,h),yellow)
        if old:
            fbox('Kromlist',s,0,1.51,2.01,.05,steel)
            fbox('Stötfångare',s,0,.52,2.09,.135,metal,.09,.047,.034)
            ftext('834',s,.541,.889,.239,'#FFFFFF')
            fbox('Frontlist',s,0,.395,1.883,.047,steel,.043,.026)
            for t in (-1,1):
                fbox('Koppelkonsol',s,t*.262,.381,.097,.192,dark,.171,.085)
                cyl('Lyktsockel',(s*(H+.009),t*.866,1.24),.076,.05,metal,(0,pi/2,0),12)
            if rear:
                for d in (-.286,.286):
                    cyl('Slutljus',(s*(H+.043),d,.911),.063,.055,red,(0,pi/2,0),12)
            if s==1:
                for rad,d,col in ((.188,.042,steel),(.153,.074,dark),(.129,.095,white)):
                    cyl('Strålkastare',(s*(H+d),0,.948),rad,.048,col,(0,pi/2,0),24)
            for t in (-1,1):
                for z,col in ((1.24,amber),(.722,red if rear else white)):
                    rad=.062 if z>1 else .104
                    cyl('Lampring',(s*(H+.026),t*.866,z),rad+.027,.062,dark,(0,pi/2,0),16)
                    cyl('Signalljus',(s*(H+.063),t*.866,z),rad,.024,col,(0,pi/2,0),16)
            rod('Dragstång',(s*H,0,.412),(s*(H+.396),0,.412),.079,dark)
            box('Koppel',(s*(H+.414),0,.412),(.104,.381,.228),metal,.024)
            box('Koppeltapp',(s*(H+.448),0,.412),(.037,.116,.134),gasket,.015)
            if s==1:
                # Gul skyddskåpa, ribbad frontplåt och krominfattade lyktor på vagn 834.
                box('Koppelkåpa',(H+.374,0,.512),(.153,.409,.126),'#EFB33B',.025)
                for z in (.319,.641,.679):
                    fbox('Pressad list',s,0,z,1.949,.019,'#55A2C0',.024,.019)
                for t in (-1,1):
                    cyl('Kromring',(H+.077,t*.866,.722),.113,.016,steel,(0,pi/2,0),18)
                    cyl('Lins',(H+.087,t*.866,.722),.087,.012,'#FFE5AE',(0,pi/2,0),18)
                    if not low:
                        for k in (-1,0,1):
                            fbox('Linsribba',1,t*.866+.039*k,.722,.006,.132,white,.006,.096)
                        for y in (.481,.764):
                            fbox('Gummiskydd',1,t*y,.518,.153,.149,gasket,.064,.074,.015)
                        rod('Torkarfäste',(nose(2.553)+.055,t*.347,2.553),(nose(2.44)+.055,t*.338,2.44),.023,steel)
                        fbox('Solskydd',1,t*.537,2.447,.747,.036,'#5D7379',.013,.044)
        else:
            fbox('Nedre sarg',s,0,.372,2.03,.115,blue,.124,.045,.045)
            if s==1: fbox('Frontpanel',s,0,.668,2.182,.581,blue,.096,.022,.042)
            if s>0:
                shield('Mintfält',s,[(-1.113,.359),(-.372,.366),(-.241,.881),(-1.121,.942)],mint,.114)
                shield('Svart mask',s,[(-1.113,.398),(-.526,.394),(-.628,.762),(-1.109,.887)],gasket,.127)
                for t in (-1,1):
                    shield('Lykthus',s,[(t*y,z) for y,z in ((.511,.443),(1.109,.463),(1.111,.893),(.662,.748))],dark,.131)
                    shield('Varselljus',s,[(t*y,z) for y,z in ((.566,.528),(.986,.554),(.976,.577),(.603,.578))],white,.139)
                    shield('Blinkers',s,[(t*y,z) for y,z in ((.662,.712),(1.061,.81),(1.061,.842),(.662,.744))],steel,.139)
                    cyl('Lins',(H+.155,t*.862,.649),.076,.037,white,(0,pi/2,0),20)
                fbox('Kylarmask',s,.246,.867,1.196,.107,cyan,.039,.092,.019)
                fbox('Kylarmask',s,-.609,.867,.81,.107,mint,.039,.092,.019)
                fbox('Registreringsskylt',s,0,.413,.48,.108,white,d=.126)
                ftext('GBG 017',s,0,.412,.102,dark,.145)
                fbox('Nummerplåt',s,s*.379,.687,.224,.141,'#103D56',.016,.081)
                ftext('2348',s,.379,.687,.101,white,.094)
                if s==1:
                    for k in range(4):
                        fbox('Kylarribba',s,0,.559+k*.057,.506,.027,'#176886',.012,.076)
                    for t in (-1,1):
                        fbox('Hörnreflex',s,t*.932,.419,.173,.032,white,.047,.123)
                        fbox('Sidoarm',s,t*.884,.717,.339,.022,cyan,.022,.097)
    if not bus:
        p=-3.27
        z0=3.423
        box('Strömavtagarfäste',(p,0,z0-.052),(1.658,1.116,.118),metal,.039)
        for t in (-1,1):
            for d in (-.632,.632):
                x=p+d
                cyl('Isolator',(x,t*.425,z0+.099),.069,.198,'#805847',n=12)
                for k in range(3):
                    cyl('Porslin',(x,t*.425,z0+.054+k*.049),.091,.018,'#BC9672',n=12)
            box('Ram',(p,t*.425,z0+.219),(1.54,.078,.068),dark,.016)
            if old:
                for sign in (-1,1):
                    apex=(p+sign*1.372,t*.435,4.35)
                    rod('Nedre saxarm',(p+sign*.325,t*.425,z0+.24),apex,.041,dark)
                    rod('Övre saxarm',apex,(p,t*.375,5.113),.034,dark)
                    cyl('Knäled',apex,.066,.089,metal,(pi/2,0,0),12)
            else:
                apex=(p-1.42,t*.385,4.462)
                rod('Nedre arm',(p+.576,t*.425,z0+.252),apex,.057,dark)
                rod('Övre arm',apex,(p+.21,t*.369,5.11),.038,dark)
                rod('Styrstag',(p+.11,t*.425,z0+.25),(p-1.13,t*.385,4.585),.021,metal)
                cyl('Knäled',apex,.078,.122,metal,(pi/2,0,0),12)
            box('Slitskenestöd',(p+0,t*.379,5.108),(.428,.069,.086),metal,.011)
        for d in (-.163,.163):
            x=p+0+d
            box('Kolslitskena',(x,0,5.172),(.065,1.418,.056),dark,.013)
            for t in (-1,1):
                rod('Ändhorn',(x,t*.689,5.162),(x,t*.91,5.028),.026,metal)
        if old:
            for x in (-5.89,-1.09,.749,2.66,4.91):
                box('Takventil',(x,0,3.231),(.53,.741,.135),metal,.064)
                for t in (-1,1):
                    box('Ventilgaller',(x,t*.368,3.233),(.343,.024,.044),dark,.01)

def gbg_flexity(v):
    # Moduler och dörrordning från Västtrafiks designmanualer 2025, sid 5.
    length,width=v.H,v.W
    long=v.model=='M34'
    twin=v.model=='M33B'
    num='601' if long else '498' if twin else '508'
    line='11' if long else '3'
    dest='Saltholmen' if long else 'Kålltorp'
    dark,blue,cream,white,iron,steel,amber=v.dark,v.blue,v.ivory,v.white,v.metal,v.steel,v.amber
    if long:
        # Två korta mellandelar och tre boggiförsedda moduler.
        joints=[-10.463,-5.205,5.183,10.469]
        bogies=[-19.207,-12.864,-3.499,3.521,12.681,19.268]
    else:
        joints=[-5.205,5.206]
        bogies=[-12.412,-2.889,2.889,12.412]
    gap=.488
    segments=list(zip([-length]+[x+gap for x in joints],[x-gap for x in joints]+[length]))
    def route_display(x,s,w=1.364):
        v.panel('Destinationsskylt',x,s,2.266,w,.337,dark,.061,.023)
        col='#0B4179' if not long else '#11191F'
        v.strip('Linjefält',x-w*.375,s,2.267,w*.226,.294,col,.075)
        v.symtext(line,x-w*.375,s,2.267,.237,white,.079)
        v.symtext(dest,x+w*.112,s,2.267,.197 if long else .219,amber,.079)
    def glazing(x,s,w,j):
        v.window(x,s,w,j)
        if j%3!=1:
            v.strip('Fönsterkant',x,s,2.496,w-.164,.017,steel,.036)
        else:
            v.strip('Vädringslucka',x,s,2.292,w-.138,.038,dark,.049)
    def cab_cheek(sign,s,head):
        X=lambda d:sign*(length-d)
        top=2.663
        # Vit framstolpe och separat förarfönster, framför första dörren.
        for color,d,inset in ((cream,.017,0),(dark,.025,.089),(v.glass,.033,.15)):
            points=[(X(.619+inset),1.297+inset),(X(1.235-inset*.26),1.297+inset),
                    (X(1.219-inset*.26),top-inset),(X((1.003 if head else .838)+inset),top-inset)]
            v.sidepoly('Förarruta' if color==v.glass else 'A-stolpe',s,points,color,d)
        v.sidepoly('Panelsöm',s,[(X(.789),.243),(X(.814),.243),(X(.916),1.267),(X(.893),1.267)],'#10425F',.009)
        v.strip('Markör',X(.687),s,1.083,.172,.051,amber,.012)
        v.strip('Hörnlist',X(.791),s,.688,.922,.032,'#106287',.017)
        v.strip('Cirkulationsgaller',X(1.467),s,2.768,.259,.095,steel,.011)
    for i,(a,b) in enumerate(segments):
        x=(a+b)*.5
        L=b-a
        end=i==0 or i==len(segments)-1
        dx=-1 if i==0 else 1
        head=dx>0 or twin
        # Förstyvad underkant, mörkt fönsterband och valmad takplåt.
        v.shell(a,b,.229,.312,blue,.039,0)
        v.shell(a,b,.312,.626,blue)
        v.shell(a,b,.626,.956,blue)
        v.shell(a,b,.956,1.269,blue)
        v.shell(a,b,1.269,2.669,dark)
        v.shell(a,b,2.669,3.041,cream)
        v.dome(a,b,3.041,3.321,cream,.387)
        box('Underrede',(x,0,.277),(L-.663,2.154,.178),dark,.045)
        for s in (-1,1):
            box('Takränna',(x,s*width,3.038),(L-1.812,.016,.051),dark)
            box('Kantlist',(x,s*width,.273),(L-.937,.023,.023),iron)
            # Oliksidiga dörrar på A/34, speglade på B.
            if end:
                X=lambda d:dx*(length-d)
                cab_cheek(dx,s,head)
                if twin or s<0:
                    v.door(X(1.814),s,1.012,True)
                    for j,q in enumerate((3.452,5.217)):
                        glazing(X(q),s,1.633,j)
                    route_display(X(3.452),s)
                    v.door(X(6.946),s,1.562)
                    if i>0 and not twin and not long:
                        glazing(X(8.501),s,1.052,2)
                        v.door(X(10.006),s,1.494,accessible=True)
                    else:
                        glazing(X(8.566),s,1.254,2)
                        glazing(X(9.992),s,1.203,0)
                    for q in (2.711,5.815,8.462):
                        v.strip('Sidoljus',X(q),s,.881,.128,.059,amber,.019)
                    v.depot_plate(X(2.886),s,1.074,num)
                else:
                    for j,(q,w) in enumerate(((1.795,.948),(3.541,1.554),(5.329,1.57),(7.034,1.502),(8.543,1.098),(9.992,1.439))):
                        glazing(X(q),s,w,j)
                    v.depot_plate(X(2.937),s,1.076,num)
                    for q in (2.68,6.238,9.966):
                        v.strip('Sidoljus',X(q),s,.881,.128,.059,amber,.019)
            elif long and L<6:
                if s<0:
                    v.door(x,s,1.587,accessible=x>0)
                    for q in (-1,1):
                        glazing(x+q*1.374,s,.928,0)
                else:
                    for j,q in enumerate((-1.262,0,1.262)):
                        glazing(x+q,s,1.104,j)
                for q in (-1,1):
                    v.strip('Lås',x+q*1.202,s,.632,.131,.037,steel,.011)
            else:
                if twin or s<0:
                    v.door(x,s,1.558,accessible=twin)
                    for j,q in enumerate((-3.511,-1.778,1.778,3.511)):
                        glazing(x+q,s,1.603,j)
                else:
                    for j,q in enumerate((-3.552,-1.776,0,1.776,3.552)):
                        glazing(x+q,s,1.595,j)
                    route_display(x,s)
                v.depot_plate(x+4.291,s,1.068,num)
                for q in (-3.877,-1.462,1.462,3.877):
                    v.strip('Sidoljus',x+q,s,.868,.124,.063,amber,.015)
            if L>6:
                for q in (-2.47,2.47):
                    v.strip('Luckskarv',x+q,s,2.837,.017,.333,steel,.014)
                for q in (-3.452,3.452):
                    v.strip('Takfäste',x+q,s,2.784,.125,.079,iron,.015)
        # Låg teknikkåpa med separata fläktar och kablage.
        for t in (-1,1):
            v.wireway(a+.894,b-.894,t*.969,3.371)
        if L<6:
            v.climate(x,3.361)
        else:
            for q in (-2.355,.711):
                xx=x+q
                box('Klimatanläggning',(xx,0,3.399),(2.58,1.614,.143),iron,.047)
                box('Kåpa',(xx,0,3.467),(2.427,1.51,.051),'#9DA8AC',.024)
                for d in (-.579,.579):
                    cyl('Fläkt',(xx+d,0,3.508),.451,.031,dark,n=20)
                    for k in range(4):
                        box('Vajer',(xx+d,0,3.532),(.889,.014,.017),steel,0,(0,0,k*pi/4))
    for x in joints:
        box('Gångbrygga',(x,0,1.744),(2*gap+.038,2.416,3.006),dark,.087)
        for j in range(-6,7):
            box('Bälgveck',(x+j*.074,0,1.713),(.049,2.531,3.075),'#46515A',.021)
        for y in (-.623,.623):
            for d in (-1,1):
                rod('Kabel till bälg',(x+d*.792,y,3.338),(x,y*.909,3.531),.036,dark)
    for x in bogies:
        for i in (-1,1):
            cyl('Axel',(x+i*.883,0,.326),.083,1.531,dark,(pi/2,0,0),12)
            for s in (-1,1):
                cyl('Löphjul',(x+i*.883,s*.75,.326),.326,.115,iron,(pi/2,0,0),8 if globals().get('low') else 24)
        for s in (-1,1):
            v.panel('Boggikåpa',x,s,.436,2.926,.449,'#105B7C',.004,.095)
            v.panel('Lucka',x,s,.422,2.887,.398,'#258FBD',.018,.081)
            for q in (-1,1):
                v.strip('Lucklås',x+q*1.179,s,.798,.142,.046,steel,.052)
                v.strip('Boggiskarv',x+q*1.331,s,.377,.021,.203,iron,.034)
    for s in (-1,1):
        driver=s==1 or twin
        tilt=.235 if driver else .191
        def foil(name,pts,color,d=.017):
            v.shield(name,s,pts,color,d)
        def txt(text,y,z,size,color,d=.044):
            label(text,(s*(v.nose(z,s)+d),s*y,z),size,color,(pi/2-atan(tilt),0,s*pi/2))
        def screen(y,z,d=.057):
            return (s*(v.nose(z,s)+d),s*y,z)
        # Sänkt svart nos och sammanhängande vindruta, omgiven av två ljusa A-stolpar.
        foil('Svart mask',[(-1.026,2.918),(1.026,2.918),(.948,1.261),(.679,1.016),(.554,.961),(-.554,.961),(-.679,1.016),(-.948,1.261)],dark,.012)
        foil('Vindruta',[(-.916,2.407),(.916,2.407),(.89,1.33),(.859,1.276),(.739,1.257),(-.739,1.257),(-.859,1.276),(-.89,1.33)],'#273D46',.021)
        foil('Glasreflex',[(-.914,2.399),(.914,2.399),(.911,2.26),(-.911,2.219)],'#42565E',.025)
        foil('LED-skylt',[(-.912,2.466),(.912,2.466),(.912,2.859),(-.912,2.859)],'#0E1318',.026)
        for t in (-1,1):
            def pair(name,p,col,d):
                foil(name,[(t*y,z) for y,z in p],col,d)
            if driver:
                pair('A-stolpe',[(.934,1.259),(1.098,1.259),(1.096,2.918),(1.007,2.918)],cream,.029)
            else:
                pair('Bakstolpe',[(.925,1.253),(1.102,1.253),(1.102,2.938),(.977,2.938)],dark,.029)
                pair('Bakre glas',[(.991,1.281),(1.064,1.281),(1.064,2.544),(1.023,2.544)],v.glass,.035)
                pair('Huv',[(1.008,2.55),(1.109,2.55),(1.109,2.97),(.998,2.97)],cream,.038)
            pair('Gummilist',[(.905,1.246),(.943,1.246),(1.012,2.884),(.944,2.884)],dark,.033)
            pair('Lykthus',[(.541,.909),(.728,.919),(.87,.989),(.972,1.245),(.879,1.252)],dark,.035)
            pair('Kromlist',[(.526,.922),(.571,.922),(.891,1.223),(.874,1.249)],steel,.041)
            pair('Varselljus',[(.52,.943),(.563,.943),(.823,1.179),(.799,1.193)],white if s>0 else v.red,.044)
            pair('Skärmlist',[(1.028,.258),(1.051,.258),(.964,.64),(.944,.64)],'#0F587C',.011)
            pair('Kåplås',[(.644,.617),(.777,.617),(.777,.689),(.644,.689)],steel,.017)
            for u,z,radius,col in ((.805,1.066,.061,white if s>0 else v.red),(.749,.988,.024,amber)):
                cyl('Lins',screen(t*u,z,.061),radius,.031,col,(0,pi/2-s*atan(tilt),0),14)
            if not driver:
                pair('Slutljus',[(.232,2.956),(.831,2.956),(.831,3.019),(.232,3.019)],v.red,.019)
        foil('Skärmskarv',[(-1.074,.607),(1.074,.607),(1.074,.628),(-1.074,.628)],'#0B496C',.012)
        foil('Nummerplåt',[(-.272,.68),(.272,.68),(.272,.907),(-.272,.907)],'#105279',.023)
        label(num,(s*(v.nose(.794,s)+.029),0,.794),.217,white,(pi/2-atan(tilt+.57),0,s*pi/2))
        if driver:
            foil('Linjefärg',[(-.872,2.49),(-.491,2.49),(-.491,2.844),(-.872,2.844)],'#154784' if not long else '#15191B',.032)
            txt(line,-.683,2.667,.304,white)
            txt(dest,.196,2.666,.239 if long else .282,amber)
            rod('Torkare',screen(.051,1.274),screen(.554,1.876),.024,dark)
            rod('Torkarblad',screen(.554,1.438),screen(.554,2.303),.019,dark)
            for t in (-1,1):
                box('Kamera',(s*(length-1.302),t*1.383,2.714),(.261,.148,.108),cream,.032)
                cyl('Lins',(s*(length-1.438),t*1.387,2.718),.04,.02,dark,(0,pi/2,0),10)
        else:
            foil('Kamerahus',[(-.086,2.938),(.086,2.938),(.086,3.029),(-.086,3.029)],dark,.026)
            cyl('Backkamera',screen(0,2.989,.043),.033,.021,v.sky,(0,pi/2,0),12)
            foil('Linjefärg',[(-.194,2.497),(.194,2.497),(.194,2.846),(-.194,2.846)],'#154784' if not long else '#15191B',.032)
            txt(line,0,2.674,.301,white)
    p=2.108
    box('Ram',(p,0,3.651),(1.767,.903,.102),iron,.025)
    for t in (-1,1):
        for d in (-.616,.616):
            cyl('Isolator',(p+d,t*.35,3.505),.086,.352,'#654D41',n=10)
        # Knäleden pekar mot förarplatsen i profil.
        apex=(p+1.462,t*.378,4.417)
        rod('Arm',(p-.58,t*.351,3.692),apex,.052,dark)
        rod('Styrstag',(p-.031,t*.351,3.694),(p+1.194,t*.379,4.556),.021,iron)
        rod('Överarm',apex,(p,t*.376,5.114),.036,iron)
        cyl('Led',apex,.082,.084,dark,(pi/2,0,0),10)
        box('Stöd',(p,t*.376,5.119),(.396,.071,.097),dark,.009)
    for d in (-.146,.146):
        box('Slitskena',(p+d,0,5.173),(.058,1.462,.054),dark,.012)
        for t in (-1,1):
            rod('Ändhorn',(p+d,t*.719,5.159),(p+d,t*.931,5.027),.025,iron)

def gbg_traffic(kind,variant=None):
    _gbg_traffic(kind,variant)
    # Dra in hela ändpartiet, inklusive industriglas och beläggningar, i plan.
    # Vid taket följer indragningen samma skärningslinje som vindrutan.
    key=variant['name'][:3] if variant else kind
    shape={'M31':(.136,.89,.169,1.406),'M32':(.152,1.24,.287,1.007),
           'M33':(.116,1.131,.235,.626),'M33B':(.116,1.131,.235,.626),
           'M34':(.116,1.131,.235,.626),'17':(.046,.624,.058,.894)}.get(key)
    if shape:
        inset,run,slope,base=shape
        H=variant['H'] if variant else 9.35 if kind=='17' else 16.5
        points=assets[next(reversed(assets))][1][0]
        for j,(x,y,z) in enumerate(points):
            if abs(x)<H-run-1: continue
            tilt=slope if x>0 else {'M31':.024,'M32':.203,'M33':.191,'M34':.191,'17':0}.get(key,slope)
            d=H-abs(x)-max(0,z-base)*tilt
            if key in ('M33','M33B','M34'): d-=max(0,min(.188,(z-.626)*.57))
            u=max(0,min(1,1-d/run))
            # Behåll sidoplåt och långa lister i samma plan. Avrundningen
            # koncentreras till hörnens stödlinjer innanför sidoväggen.
            edge=1.275 if kind=='17' else 1.325
            fall=max(0,min(1,(edge-abs(y))/.24))
            points[j]=(x,y*(1-inset*fall*u*u*(3-2*u)),z)

for gbg_vehicle in ('M29','M33B','17'):
    gbg_traffic(gbg_vehicle)

# Natural Earth, Admin 1 (public domain). Plan skala 1:1 000 000, höjd är grafisk.
start('Sverigekarta · 21 län')
regions=json.loads((root/'lan.json').read_text())
for i,(key,outlines) in enumerate(regions.items()):
    h=.057 if key=='SE-O' else .026+.004*(i%3)
    col='#E8A33D' if key=='SE-O' else ['#176495','#3989AD','#589BAC','#1F5676','#377597'][i%5]
    for poly in outlines:
        n=len(poly)
        v=[(x,y,z) for z in [0,h] for x,y in poly]
        mesh(key,v,[tuple(reversed(range(n))),tuple(range(n,2*n))]+[(j,(j+1)%n,n+(j+1)%n,n+j) for j in range(n)],col)
cyl('Göteborg',(-.230525,-.499873,.05),.015,.1,'#C3422A',n=12)
sphere('Nål',(-.230525,-.499873,.107),(.022,.022,.022),'#DC422D')
box('Skylt',(-.364,-.500,.106),(.245,.061,.012),'#153B55')
label('GÖTEBORG',(-.364,-.500,.114),.041,'#FFF1D6',(0,0,0))

# Nordpil och grafisk skalstock. Länens höjder är grafiska.
box('Skylt',(-.269,.436,.017),(.265,.406,.034),'#153B55',.014)
for side in (-1,1):
    mesh('Kompass',[(-.269,.527,.035),(-.269+side*.056,.36,.035),(-.269,.397,.035)],[(0,1,2)],'#F4BB4B' if side>0 else '#FFFFFF')
label('N',(-.269,.565,.037),.049,'#FFFFFF',(0,0,0))
for j in range(4):box('Skalstock',(-.344+j*.05,.321,.036),(.05,.018,.004),'#F4BB4B' if j%2 else '#FFFFFF')
label('200 km',(-.269,.277,.037),.044,'#FFFFFF',(0,0,0))
cyl('Ring',(-.230525,-.499873,.061),.025,.007,'#FFFAE3',n=24)

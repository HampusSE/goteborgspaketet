from pathlib import Path
import base64,json,sys
here=Path(__file__).resolve().parent
src=here.parents[1]
out=src
out.mkdir(exist_ok=True)
data=json.loads((src/'modeller.json').read_text('utf8'))
order=json.loads((src/'ordning.json').read_text('utf8'))
sequence=[1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,44,21,28,30,26,34,17,45,33,23,29,39,46,19,32,31,18,40,47,24,36,37,22,35,48,25,43,41,27,42,49,38,50,20]
assert sorted(sequence)==list(range(1,51))
data.sort(key=lambda m:sequence.index(order.index(m['id'])+1))
colors={'Trafik':['#2467ff','#1ce3ff'],'Kulturarv':['#8b55ee','#ff9845'],'Hamn':['#00c4d6','#3771ff'],'Silhuett':['#324bfe','#ec4f73'],'Gaturum':['#1b75c4','#39eda6'],'Kartor':['#275cef','#ffbd27']}
angles={'Trafik':[.91,.236],'Kulturarv':[.59,.316],'Hamn':[.69,.303],'Silhuett':[.58,.309],'Gaturum':[.58,.30],'Kartor':[.18,1.30]}
special={'kontaktledning-24-m':[1.185,.238],'gatlykta-gjutjarn':[.58,.16],'hallplats-kalltorp':[.2,.11],'lappstiftet':[.58,.225],'karlatornet':[.61,.234],'alvsborgsbron':[.96,.21],'hisingsbron':[1.19,.25],'eriksbergskranen':[.47,.24],'gatuspar-12-m':[.65,.55],'trottoar-12-m':[.68,.54],'spargata-12-m':[.68,.55],'ostindiefararen-gotheborg':[.71,.265],'nya-alvsborgs-fastning':[.42,.51],'paddan-4-kanalbat':[.76,.385],'gathenhielmska-kulturreservatet-trahusgard':[.52,.47],'m34-11-saltholmen':[1.04,.205]}
def read(f):return (here/f).read_text('utf-8-sig')
def encoded(b):return base64.b64encode(b).decode('ascii')
import math
for key,(x,y,z) in json.loads((src/'src'/'views.json').read_text('utf-8-sig')).items():
 special[key]=[math.atan2(x,-y), math.atan2(z,math.hypot(x,y))]
for i,m in enumerate(data):
 m.update(halo={'kontaktledning-24-m':1.0,'gatlykta-gjutjarn':.94,'kajpollare':.5,'alvsborgsbron':.3,'livboj-kaj':.35,'hallplats-kalltorp':.24}.get(m['id'],0),no=i,tint=colors[m['category']],angle=special.get(m['id'],angles[m['category']]))
(here/'models.json').write_text(json.dumps(data,ensure_ascii=False),'utf8')
if 'init' in sys.argv:sys.exit()
html=read('stage.html').replace('/*STYLE*/',read('stage.css')).replace('/*LOGIC*/',read('stage.js'))
html=html.replace('__SHADERS__',json.dumps([read(f) for f in ['room.frag','mesh.vert','mesh.frag','shadow.vert','shadow.frag','sun.vert']]))
html=html.replace('__MAPS__',json.dumps([encoded((src/'PBR'/('GBG-'+kind+'.png')).read_bytes()) for kind in ['Normal','RM']]))
html=html.replace('__META__',json.dumps(data,ensure_ascii=False,separators=(',',':')))
html=html.replace('__MEDIA__','['+','.join(read('cache/'+m['id']+'.json') for m in data)+']')
html=html.replace('__SUMMER__',encoded((here/'kaj.png').read_bytes()))
p=out/'Katalog.html'
p.write_text(html,'utf8')
(src/'Katalog.html').write_bytes(p.read_bytes())
print(p.name,len(html))

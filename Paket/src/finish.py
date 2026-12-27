"""Shared packed PBR materials, per-corner UV mapping and sign geometry checks."""
import bpy,numpy as np,re,os,json,functools
from mathutils import Vector
from mathutils.bvhtree import BVHTree
from pathlib import Path
from PIL import Image
# label / roughness / metallic / relief / texture span in metres
profiles=[
('Emalj',.29,.08,.008,2),('Glas',.145,.25,.002,2),('Stål',.32,.82,.024,1.2),('Gummi',.84,0,.045,.45),
('Trä',.59,0,.095,2.1),('Granit',.86,0,.115,1.2),('Tegel',.82,0,.13,4),('Takplåt',.49,.45,.028,2),
('Puts',.78,0,.065,3),('Text',.6,0,0,1),('Brons',.31,.76,.036,.65),('Målat järn',.44,.22,.026,1),
('Segelduk',.88,0,.078,2.8),('Blad',.67,0,.06,.65),('Asfalt',.89,0,.135,2),('Keramik',.4,.02,.032,1.5)]
class Tint(str):
    def __new__(cls,value,tag):
        obj=super().__new__(cls,value);obj.tag=tag;return obj
def atlas(out,mat):
    rng=np.random.default_rng(411)
    n=128
    maps=[np.zeros((4*n,4*n,3),np.uint8) for i in range(2)]
    y,x=np.indices((n,n))
    for j,(name,r,m,b,span) in enumerate(profiles):
        noise=rng.normal(size=(n,n))
        mid=sum(np.roll(noise,(a,d),axis=(0,1)) for a in range(-2,3) for d in range(-2,3))/5
        h=noise*.55+mid*.48
        if j==4:
            h=h*.24+np.sin(.97*y+.6*np.sin(x*.183)+1.9*np.sin(x*.053+y*.12))+.17*np.sin(y*.45)
        if j in (2,7):h=.28*h+np.sin(2.31*y)*.38
        if j==6:
            h=h*.22-2.45*((y%8==0)|((x+(y//8%2)*8)%16==0))
        if j==12:h=.21*h+.38*np.cos(x*np.pi)+.38*np.cos(y*np.pi)
        if j==13:h=.42*h+.43*np.sin((x+y)*.54)
        dy,dx=np.gradient(h)
        normal=np.stack([-dx*b,dy*b,np.ones_like(h)],axis=-1)
        normal/=np.linalg.norm(normal,axis=-1,keepdims=True)
        for k,arr in enumerate([np.stack([np.ones_like(h),r+np.clip(h*b*.58,-.16,.13),np.full_like(h,m)],-1),normal*.5+.5]):
            row=3-j//4;col=j%4
            maps[k][row*n:(row+1)*n,col*n:(col+1)*n]=np.rint(np.clip(arr,0,1)*255).astype('uint8')
    nodes=mat.node_tree.nodes;link=mat.node_tree.links.new
    pbr=nodes.get('Principled BSDF')
    pbr.inputs['Specular IOR Level'].default_value=.5
    for i,stem in enumerate(['GBG-RM','GBG-Normal']):
        path=out/'PBR'/(stem+'.png');path.parent.mkdir(exist_ok=True,parents=True)
        Image.fromarray(maps[i]).save(path)
        img=bpy.data.images.load(str(path));img.colorspace_settings.name='Non-Color';img.pack();img.filepath='//../PBR/'+path.name
        tex=nodes.new('ShaderNodeTexImage');tex.image=img;tex.location=(-790,-150-400*i)
        if i:
            normal=nodes.new('ShaderNodeNormalMap');normal.location=(-315,-530)
            link(tex.outputs['Color'],normal.inputs['Color']);link(normal.outputs['Normal'],pbr.inputs['Normal'])
        else:
            sep=nodes.new('ShaderNodeSeparateColor');sep.location=(-345,-90);link(tex.outputs[0],sep.inputs[0])
            link(sep.outputs[1],pbr.inputs['Roughness']);link(sep.outputs[2],pbr.inputs['Metallic'])
@functools.lru_cache(None)
def surface(obj,tag,c):
    a=tag.lower()
    if a.startswith('@'):return 9
    # In 'granit', the suffix 'nit' is not a metal rivet.
    if 'granit' in a:return 5
    if c in {'#456778','#567c8a','#70929b','#496678','#506d7c','#506e7e','#325253','#476373','#567b88','#66878e','#59767e','#57737e','#7f938f'}:return 1
    if obj.startswith('Universeum') and c in {'#bc9066','#b38861','#ae8360','#c19973','#c59f74','#deb478'}:return 4
    if c=='#b4bdb9':return 2
    if a in {'bärlina','lyftlina','lyktsockel','ankare'}:return 2
    if obj.startswith(('M1 ','M2','M3','Buss','Paddan','Älvsnabben','Kontaktledning')) and ('sockel' in a or 'fundament' in a or 'fästen' in a):return 11
    if obj.startswith('GöteborgsOperan') and c in {'#b35846','#974a3c'}:return 6
    if obj.startswith('Nya Älvsborg') and c in {'#978878','#a99a86'}:return 5
    if re.search('gummi|bälg|fender|däckprofil|busshjul|torkarblad',a):return 3
    if re.search('spröjs|fönsterpost|karm|glasram|listverk|glasboxram|fönsterbåge',a):return 11
    if re.search('fönster|glas|spegling|ruta|reflex|lins|vatten|överljus|ljuskälla',a):return 1
    if re.search('mässing|brons|krona|guld|juvel|riksäpple|koppar|kors|knopp',a) or c in ['#cf963d','#daa044','#f2be54']:return 10
    if re.search('räls|kätting|vajer|kabel|nav|bult|nit|krom|axel|skarv|slitskena|järnband|hjulmutter|gångjärn|kontakttråd|handtag|kanon$|vajer|stål|kedja',a):return 2
    if re.search('löv|vegetation|bladverk|gräs|buske',a):return 13
    if re.search('segel|flagga|vimpel|duk|markis|våd|vant|vevling|tågvirke|lina|brass',a):return 12
    if re.search('bräd|timmer|trä|stam|gren|plank|panelbräda|bordläggning|tross|bogspröt|mesan|rorkult|åror|rå$|sittbänk|durk',a):return 4
    if re.search('plåt|fals|takfot|ränna|takprofil|stuprör|kåpa|takås|takfall|fläns|huvudbalk|ventil|taknock',a):return 7
    if re.search('sockel|sten|granit|betong|fundament|pelare|murverk|häll|klippa|terräng|kajtrappa|pylon',a):return 5
    if re.search('tegelpann|kakel|keramik|porslin|isolator',a):return 15
    if re.search('tegel|skorsten',a):return 6
    if re.search('järn|stång|stolpe|armatur|hjul|räcke|galler|underrede|koppel|boggi|fäste|balk|stag|ram|ben|grind|fläkt|tralla|stål|kran|tornspir',a):return 11
    if obj.startswith(('M1 ','M2','M3','Buss','Paddan','Älvsnabben','Hållplats','Livboj','Sverigekarta')):return 0
    if obj.startswith('Lind'):return 4
    if obj.startswith('Spårgata'):return 14 if c=='#696a69' else 2 if c=='#99a0a1' else 5
    if obj.startswith('Trottoar'):return 5
    if obj.startswith(('Gatlykta','Kajpollare','Kontaktledning','Eriksberg','Hisingsbron','Älvsborgsbron')):return 14 if c in ['#505761','#65686d'] else 11
    if obj.startswith('Parkbänk'):return 4 if c=='#9a5434' else 11
    if obj.startswith(('Ostindiefararen','Landshövdingehus')):
        if c in ['#354954','#405a64','#61757b','#364c59','#547483','#243c43','#283a42']:return 1
        if c in ['#ba8061','#d4c0a2','#73675d','#988877']:return 8
        if c in ['#495558','#994d35','#595c60']:return 7
        return 4
    if obj.startswith(('Läppstiftet','Karlatornet','Kuggen')):return 15
    if obj.startswith(('Skansen','Domkyrkobrunnen')):return 5
    if obj.startswith(('Oscar Fredrik','Kronhuset','Stora Saluhallen','Göteborg Grand Central')):return 6
    if obj.startswith(('Kronhusbodarna','Gathenhielm','Drottning Kristina')):return 4
    return 8
def uvmap(m,colors):
    if not len(m.polygons):return
    idx=np.array([surface(m.name,getattr(c,'tag',''),str(c).lower()) for c in colors])
    assert len(idx)==len(m.polygons),m.name
    nv=len(m.vertices);nl=len(m.loops);nf=len(m.polygons)
    def arr(seq,key,n,t):
        b=np.empty(n,t);seq.foreach_get(key,b);return b
    a=arr(m.vertices,'co',nv*3,'f').reshape(-1,3)
    p=a[arr(m.loops,'vertex_index',nl,'i')]
    cnt=arr(m.polygons,'loop_total',nf,'i')
    starts=arr(m.polygons,'loop_start',nf,'i')
    normal=arr(m.polygons,'normal',nf*3,'f').reshape(-1,3)
    axis=np.repeat(abs(normal).argmax(1),cnt)
    proj=np.column_stack([np.where(axis==0,p[:,1],p[:,0]),np.where(axis==2,p[:,1],p[:,2])])
    bounds=np.minimum.reduceat(proj,starts,axis=0)
    extent=np.maximum.reduceat(proj,starts,axis=0)-bounds
    span=np.array([j[-1] for j in profiles])[idx]
    dist=np.maximum(extent,span[:,None])
    tex=(proj-np.repeat(bounds,cnt,axis=0))/np.repeat(dist,cnt,axis=0)
    offset=np.column_stack([idx%4,idx//4])
    uv=(np.repeat(offset,cnt,axis=0)+.048+tex*.904)/4
    layer=m.uv_layers.new(name='Yta')
    layer.data.foreach_set('uv',uv.astype('f').ravel())
    return [profiles[i][0] for i in sorted(set(idx))]
def check_text(name,v,f,c):
    # Detect occluded glyphs by casting from individual glyph triangles outwards.
    labels={}
    for i,q in enumerate(c):
        if q.tag.startswith('@'):labels.setdefault(q.tag,[]).append(i)
    if not labels:return []
    bvh=BVHTree.FromPolygons(v,f)
    out=[]
    for tag,faces in labels.items():
        bad=[];tests=0;back=[];lum=[]
        for i in faces:
            poly=[Vector(v[j]) for j in f[i]]
            d=(poly[1]-poly[0]).cross(poly[2]-poly[0]).normalized()
            pos=sum(poly,Vector())/len(poly);tests+=1
            q=bvh.ray_cast(pos+d*.00008,d,.065)
            if q[2]!=None:bad.append([round(q[3],5),c[q[2]].tag])
            q=bvh.ray_cast(pos-d*.00008,-d,.18)
            if q[2]!=None:back.append(str(c[q[2]]))
        if bad:print('OCCLUDED',name,tag,len(bad),tests,bad[0],flush=True)
        out.append(dict(model=name,text=tag.split('|',1)[1],samples=tests,blocked=len(bad),foreground=str(c[faces[0]]),background=max(set(back),key=back.count) if back else None))
    return out


def fix_tangents(path):
    # A degenerate UV derivative on a thin triangle may yield a zero tangent.
    # Choose the least aligned coordinate axis and make an orthogonal tangent.
    import struct
    buf=bytearray(path.read_bytes())
    size=struct.unpack_from('<I',buf,12)[0]
    doc=json.loads(buf[20:20+size])
    attr=doc['meshes'][0]['primitives'][0]['attributes']
    def floats(key,n):
        acc=doc['accessors'][attr[key]];view=doc['bufferViews'][acc['bufferView']]
        assert acc['componentType']==5126
        return np.ndarray((acc['count'],n),'<f4',buffer=buf,offset=28+size+view.get('byteOffset',0)+acc.get('byteOffset',0),strides=(view.get('byteStride',4*n),4))
    t=floats('TANGENT',4);norm=floats('NORMAL',3)
    bad=np.abs(np.linalg.norm(t[:,:3],axis=1)-1)>.0001
    if np.any(bad):
        n=norm[bad];u=np.eye(3)[np.argmin(np.abs(n),axis=1)]
        a=np.cross(n,u)
        t[bad,:3]=a/np.linalg.norm(a,axis=1,keepdims=True)
        print('Tangent fallback',path.name,int(bad.sum()))
        path.write_bytes(buf)

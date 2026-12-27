"""Build with the Blender 4.5 Python module in a fresh process, see README."""
import bpy,bmesh,os,sys,uuid,json,re,unicodedata,functools
from math import *
from visibility import visible
from finish import atlas,uvmap,Tint,check_text
from mathutils import Vector, Euler, Matrix
from pathlib import Path
import numpy as np
root=Path(__file__).resolve().parent
out=Path(os.environ.get('GBG_OUT',root.parent/'dist')).resolve()
for folder in ('Blender','GLB/LOD0','GLB/LOD1','Bilder'):
    (out/folder).mkdir(exist_ok=True,parents=True)
bpy.ops.wm.read_factory_settings(use_empty=True)
sc=bpy.context.scene
sc.name='Göteborg • Spårvagnsgatan'
sc.unit_settings.system='METRIC'
sc.render.engine='CYCLES'
sc.cycles.samples=16
sc.cycles.use_denoising=True
sc.cycles.max_bounces=3
sc.cycles.diffuse_bounces=2
sc.view_settings.view_transform='Khronos PBR Neutral'
sc.world=bpy.data.worlds.new('Dagsljus')
sc.world.use_nodes=True
world=sc.world.node_tree.nodes.get('Background')
world.inputs[0].default_value=(.68,.81,1,1)
world.inputs[1].default_value=1.05
sc.render.image_settings.file_format='PNG'
sc.render.film_transparent=True
sc.render.resolution_percentage=100
sc.render.resolution_x=1260
sc.render.resolution_y=960
bpy.context.preferences.filepaths.save_version=0
def gpu():
    p=bpy.context.preferences.addons['cycles'].preferences
    try:
        p.compute_device_type='OPTIX';p.refresh_devices()
        if any(d.type=='OPTIX' for d in p.devices):
            for d in p.devices:d.use=d.type=='OPTIX'
            sc.cycles.device='GPU'
    except Exception: pass
gpu()
def put(name,data):
    o=bpy.data.objects.new(name,data)
    sc.collection.objects.link(o)
    return o
def sun(name,loc,energy,color,angle):
    l=bpy.data.lights.new(name,'SUN')
    l.energy=energy;l.color=color;l.angle=angle
    o=put(name,l)
    o.rotation_euler=Vector(loc).to_track_quat('Z','Y').to_euler()
    return o
cards=[]
for xyz,watt in [((1,-.28,.6),.37),((-.74,.66,.28),.38)]:
    lt=bpy.data.lights.new('Softbox','AREA')
    lt.shape='RECTANGLE';lt.color=(.91,.95,1)
    cards.append((put('Studioreflex',lt),xyz,watt))
key=sun('Sol',(-4,-6,9),2.35,(1,.87,.71),.18)
rim=sun('Himmelsljus',(2,3,4),1.25,(.75,.88,1),.3)
cam=put('Kamera',bpy.data.cameras.new('Studio'))
sc.camera=cam
cam.data.type='ORTHO'
cam.data.clip_end=10000
mat=bpy.data.materials.new('GBG • Ytor | PBR')
mat.use_nodes=True
nd=mat.node_tree
pbr=nd.nodes.get('Principled BSDF')
pbr.inputs['Roughness'].default_value=.62
pbr.inputs['Specular IOR Level'].default_value=.27
attr=nd.nodes.new('ShaderNodeVertexColor')
attr.layer_name='Kulör';attr.location=(-490,260)
nd.links.new(attr.outputs[0],pbr.inputs['Base Color'])
atlas(out,mat)
@functools.lru_cache(None)
def rgb(c):
    c=c.strip('#')
    if len(c)==3:c=''.join(i*2 for i in c)
    assert len(c)==6,c
    return tuple(int(c[i:i+2],16)/255 for i in (0,2,4))+(1.,)
def slug(s):
    return re.sub('[^a-z0-9]+','-',unicodedata.normalize('NFKD',s).encode('ascii','ignore').decode().lower()).strip('-')
records=[];low=False;assets={};cats={};current=None
def start(name):
    global current
    assert name not in assets,name
    current=([],[],[])
    assets[name]=(category,current)
def mesh(name,verts,faces,color):
    v,f,c=current
    ix=len(v)
    v.extend(tuple(x) for x in verts)
    color=Tint(color,name)
    for face in faces:
        f.append(tuple(int(j)+ix for j in face))
        c.append(color)
def move(name,loc,rot,v,f,c):
    M=rot.to_matrix() if hasattr(rot,'to_matrix') else Euler(rot).to_matrix()
    q=Vector(loc)
    mesh(name,[q+M@Vector(a) for a in v],f,c)
cube=[(i,j,k) for k in (-1,1) for i,j in [(-1,-1),(1,-1),(1,1),(-1,1)]]
cf=[(3,2,1,0),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)]
@functools.lru_cache(None)
def block(size,bevel):
    pts=[tuple(i*x/2 for i,x in zip(a,size)) for a in cube]
    if not bevel or bevel<.012:return pts,cf
    bm=bmesh.new()
    vs=[bm.verts.new(a) for a in pts]
    for f in cf:bm.faces.new([vs[i] for i in f])
    bmesh.ops.bevel(bm,geom=list(bm.verts)+list(bm.edges),offset=min(bevel,min(size)*.4),segments=1,affect='EDGES')
    bm.verts.index_update()
    res=([tuple(x.co) for x in bm.verts],[tuple(x.index for x in face.verts) for face in bm.faces])
    bm.free()
    return res
def box(name,loc,size,color,bevel=0,rot=(0,0,0)):
    v,f=block(tuple(size),0 if low else bevel)
    move(name,loc,rot,v,f,color)
def cyl(name,loc,radius,depth,color,rot=(0,0,0),n=32):
    n=min(n,8 if radius<.055 else 14 if radius<.16 else 24 if radius<1 else 36)
    if low:n=min(n,5 if radius<.2 else 9)
    v=[(radius*cos(tau*i/n),radius*sin(tau*i/n),z) for z in (-depth/2,depth/2) for i in range(n)]
    f=[tuple(reversed(range(n))),tuple(range(n,2*n))]+[(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)]
    move(name,loc,rot,v,f,color)
def rod(name,p1,p2,radius,color):
    a,b=Vector(p1),Vector(p2)
    if (b-a).length>1e-6:cyl(name,(a+b)*.5,radius,(b-a).length,color,(b-a).to_track_quat('Z','Y'),6 if radius<.1 else 10)
def sphere(name,loc,size,color):
    bm=bmesh.new();bmesh.ops.create_icosphere(bm,subdivisions=1 if low else 2,radius=1)
    bm.verts.index_update()
    mesh(name,[tuple(p+s*t for p,s,t in zip(loc,size,v.co)) for v in bm.verts],[tuple(x.index for x in face.verts) for face in bm.faces],color)
    bm.free()
def label(text,loc,size,color,rot=(pi/2,0,0)):
    ft=bpy.data.curves.new('Skylt','FONT')
    ft.body=text;ft.size=size;ft.resolution_u=2 if low else 5;ft.align_x='CENTER';ft.align_y='CENTER'
    temp=put('Text',ft)
    bpy.context.view_layer.update()
    m=temp.to_mesh()
    move('@'+str(len(current[1]))+'|'+text,loc,rot,[v.co.copy() for v in m.vertices],[tuple(f.vertices) for f in m.polygons if f.area>1e-11],color)
    temp.to_mesh_clear();bpy.data.objects.remove(temp,do_unlink=True);bpy.data.curves.remove(ft)
def make(name,v,f,c):
    m=bpy.data.meshes.new(name)
    m.from_pydata(v,[],f)
    m.materials.append(mat)
    layer=m.color_attributes.new(name='Kulör',domain='CORNER',type='BYTE_COLOR')
    cols=np.repeat(np.asarray([rgb(i) for i in c],dtype=np.float32),[len(q) for q in f],axis=0)
    layer.data.foreach_set('color_srgb',cols.ravel())
    m.color_attributes.active_color_index=0
    if name!='Temp':
        m['Ytor']=', '.join(uvmap(m,c))
    m.validate(verbose=False)
    m.update()
    if name!='Temp':
        # The glTF tangent exporter requires only triangles or quads.
        if any(len(poly.vertices)>4 for poly in m.polygons):
            bm=bmesh.new();bm.from_mesh(m)
            bmesh.ops.triangulate(bm,faces=[face for face in bm.faces if len(face.verts)>4])
            bm.to_mesh(m);bm.free()
        m.polygons.foreach_set('use_smooth',np.ones(len(m.polygons),dtype=bool))
        m.set_sharp_from_angle(angle=radians(31))
        m.update()
    return m
def lod(name,v,f,c):
    proxy=make('Temp',v,f,c)
    keep=visible(proxy)
    for j,col in enumerate(c):
        if col.tag.startswith('@'):keep[j]=True
    idx={};faces=[];cols=[]
    layer=proxy.color_attributes['Kulör']
    for i in np.flatnonzero(keep):
        poly=proxy.polygons[int(i)]
        faces.append(tuple(idx.setdefault(j,len(idx)) for j in poly.vertices))
        cols.append(c[i])
    bpy.data.meshes.remove(proxy)
    return make(name,[v[j] for j in idx],faces,cols)
def export(o,path):
    bpy.context.view_layer.objects.active=o;o.select_set(True)
    bpy.ops.export_scene.gltf(filepath=str(path),use_selection=True,export_animations=False,export_vertex_color='ACTIVE',export_yup=True,export_texcoords=True,export_tangents=True)
    o.select_set(False)
    from finish import fix_tangents
    fix_tangents(path)
def aim(points,view,margin=1.15):
    direction=Vector(view).normalized()
    q=direction.to_track_quat('Z','Y')
    cam.rotation_euler=q.to_euler()
    rot=np.asarray(q.to_matrix())
    a=points@rot
    lo=a.min(0);hi=a.max(0);w,h,d=hi-lo
    scale=margin*max(w,h*sc.render.resolution_x/sc.render.resolution_y)
    cam.data.ortho_scale=scale
    cam.location=Vector(rot@((hi+lo)/2))+direction*(max(scale,d)*2+1)
    # Softbox on the viewer's right for satin, brass, painted steel and glass.
    for light,axis,energy in cards:
        light.location=Vector(rot@((hi+lo)/2))+Vector(axis)*scale*.76
        light.rotation_euler=Vector(axis).to_track_quat('Z','Y').to_euler()
        light.data.size=scale*.36;light.data.size_y=scale*.99
        light.data.energy=scale**2*energy
    return scale
def render(path):
    sc.render.filepath=str(path)
    bpy.ops.render.render(write_still=True)
def ground():
    m=bpy.data.meshes.new('Studio')
    m.from_pydata([(-1,-1,0),(1,-1,0),(1,1,0),(-1,1,0)],[],[(0,1,2,3)])
    g=put('Studio',m)
    m1=bpy.data.materials.new('Papper');m1.diffuse_color=(.66,.72,.74,1)
    m.materials.append(m1)
    return g
g=ground();g.visible_camera=False
def preview(o,v,path,cat):
    a=np.asarray(v)
    view=(.64,-1,.49)
    if cat=='Trafik':view=(1.16,-1,.37)
    if 'hållplats' in o.name.lower():view=(.23,-1,.125)
    if 'Skylt' in o.name:view=(.27,-1,.23)
    if 'Karlatornet' in o.name or 'Läppstift' in o.name:view=(.65,-1,.34)
    if 'bro' in o.name.lower():view=(.78,-1,.36)
    if 'Hisingsbron' in o.name:view=(1.68,-1,.49)
    if 'Götheborg' in o.name:view=(.81,-1,.42)
    if 'Universeum' in o.name:view=(-.09,-1,.185)
    if 'GöteborgsOperan' in o.name:view=(-.21,-1,.152)
    if 'Världskulturmuseet' in o.name:view=(.87,-1,.22)
    if 'Grand Central' in o.name:view=(.68,-1,.36)
    if 'kran' in o.name:view=(.44,-1,.32)
    if 'Sverige' in o.name:view=(.12,-.54,1.52)
    view=json.loads((root/'views.json').read_text('utf-8-sig')).get(path.stem,view)
    scale=aim(a,view)
    g.scale=(scale*15,scale*15,1);g.location.z=a.min(0)[2]-.0004*scale
    if path.stem not in os.getenv('GBG_REUSE','').split(',') or not path.exists():render(path)
    with bpy.context.temp_override(id=o):bpy.ops.ed.lib_id_load_custom_preview(filepath=str(path))
names=json.loads((root/'names.json').read_text('utf8'))
def build():
    checks=[];lowchecks=[]
    from seams import clean
    for name,(cat,(v,f,c)) in assets.items():
        v,f,c=clean(v,f,c)
        proxies[name]=(cat,clean(*proxies[name][1]))
        id=slug(name)
        print('MODEL',name,len(v),len(f),flush=True)
        assert not any(a['id']==id for a in records)
        checks+=check_text(name,v,f,c)
        lowchecks+=check_text(name,*proxies[name][1])
        public=names.get(name,name)
        o=put(public,make(name,v,f,c))
        o['GBG_ID']=id
        o.asset_mark()
        uid=cats.setdefault(cat,str(uuid.uuid5(uuid.NAMESPACE_URL,'gbgpack/'+cat)))
        o.asset_data.catalog_id=uid
        o.asset_data.description='Göteborg • '+cat+' • meter • färgat mesh'
        for t in ['Göteborg',cat,'LOD0','Sweden']:o.asset_data.tags.new(t)
        path=out/'Bilder'/(id+'.png')
        preview(o,v,path,cat)
        tris=[]
        for i,m in enumerate([o.data,lod(name+' LOD1',*proxies[name][1])]):
            m.calc_loop_triangles()
            tris.append(len(m.loop_triangles))
            obj=o if not i else put(public+' LOD1',m)
            m.name=public+(' LOD1' if i else '')
            export(obj,out/'GLB'/('LOD'+str(i))/(id+'.glb'))
            if i:
                if os.getenv('GBG_LOD_CHECK'):
                    o.hide_render=True
                    render(out/'lod'/path.name)
                    o.hide_render=False
                bpy.data.objects.remove(obj,do_unlink=True);bpy.data.meshes.remove(m)
        sc.collection.objects.unlink(o)
        records.append(dict(name=public,id=id,original=name,surfaces=o.data["Ytor"],category=cat,meters=np.ptp(np.array(v),axis=0).round(3).tolist(),triangles=tris,colors=sorted(set(c))))
        print('DONE',id,tris,flush=True)
        assets[name]=(cat,None)
    for l,_,_ in cards:bpy.data.objects.remove(l,do_unlink=True)
    bpy.data.objects.remove(g,do_unlink=True)
    for q,lo in zip(checks,lowchecks,strict=True):
        assert lo['text']==q['text']
        q['model']=names.get(q['model'],q['model'])
        q['samplesLOD1']=lo['samples'];q['blockedLOD1']=lo['blocked']
        def lum(c):
            x=np.asarray(rgb(c)[:3])
            return float(np.dot(np.where(x<=.04045,x/12.92,((x+.055)/1.055)**2.4),[.2126,.7152,.0722]))
        def cr(t):
            a,b=sorted([lum(t['foreground']),lum(t['background'])])
            return round((b+.05)/(a+.05),2)
        q['contrast']=cr(q);q['contrastLOD1']=cr(lo)

    (out/'skyltar.json').write_text(json.dumps(checks,ensure_ascii=False,indent=2),encoding='utf8')
    (out/'modeller.json').write_text(json.dumps(records,ensure_ascii=False,indent=2),encoding='utf8')
    (out/'Blender'/'blender_assets.cats.txt').write_text('VERSION 1\n'+''.join(f'{v}:Göteborg/{k}:Göteborg-{k}\n' for k,v in cats.items()),encoding='utf8')
def generate():
    global category
    scope=globals().copy()
    for file,category in [('street','Gaturum'),('harbour','Hamn'),('historic','Kulturarv'),('heritage','Kulturarv'),('modern','Silhuett'),('city','Silhuett'),('river','Silhuett'),('oldtown','Kulturarv'),('reserve','Kulturarv'),('map','Kartor'),('ferry','Hamn'),('transit','Trafik'),('trams','Trafik'),('variants','Trafik'),('bridge','Silhuett'),('universeum','Silhuett')]:
        if os.getenv('GBG_ONLY') and file not in os.getenv('GBG_ONLY').split(','):continue
        code=(root/(file+'.py')).read_text(encoding='utf-8-sig')
        exec(compile(code,file+'.py','exec'),scope)
def run():
    global low,proxies,assets
    low=True
    generate()
    proxies=assets
    low=False
    assets={}
    generate()
    assert proxies.keys()==assets.keys()
    if os.getenv('GBG_SIGNS'):
        for data in (assets,proxies):
            report=[]
            for name,(cat,geo) in data.items():report.extend(check_text(name,*geo))
            (out/('checks'+str(int(data is proxies))+'.json')).write_text(json.dumps(report,ensure_ascii=False,indent=2),encoding='utf8')
        return
    build()
    sc.render.film_transparent=False
    if (root/'scene.py').is_file() and not os.getenv('GBG_ONLY'):exec((root/'scene.py').read_text(encoding='utf-8-sig'),globals().copy())
    sc.cycles.device='CPU'
    sc.render.filepath='//render/'
    bpy.ops.wm.save_as_mainfile(filepath=str(out/'Blender'/'Goteborg.blend'),compress=True)
if __name__=='__main__':run()

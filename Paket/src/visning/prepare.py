from pathlib import Path
import math,json,base64,gzip,io
import numpy as np
from PIL import Image
import moderngl as gl
here=Path(__file__).resolve().parent
src=here.parents[1]
out=here/'cache'
out.mkdir(exist_ok=True)
data=json.loads((src/'modeller.json').read_text('utf8'))
order=json.loads((src/'ordning.json').read_text('utf8'))
data.sort(key=lambda m:order.index(m['id']))
ctx=gl.create_standalone_context(require=430)
depth=ctx.depth_texture((1664,1664))
depth.compare_func=''
depth.filter=(gl.NEAREST,gl.NEAREST)
fbo=ctx.framebuffer(depth_attachment=depth)
prog=ctx.program(vertex_shader="""#version 430
uniform mat3 R;in vec3 p;
void main(){gl_Position=vec4(R*p,1);}
""",fragment_shader="""#version 430
void main(){}""")
comp=ctx.compute_shader("""#version 430
layout(local_size_x=128) in;
layout(std430,binding=0) readonly buffer P{vec4 p[];};
layout(std430,binding=1) readonly buffer N{vec4 n[];};
layout(std430,binding=2) buffer A{vec2 a[];};
uniform mat3 R;uniform sampler2D z;
void main(){
 int i=int(gl_GlobalInvocationID.x);
 if(i>=p.length())return;
 vec3 m=R*n[i].xyz;
 float w=max(0.,-m.z);
 if(w<.01)return;
 vec3 q=R*(p[i].xyz+.0015*n[i].xyz);
 q=q*.5+.5;
 float d=q.z-textureLod(z,q.xy,0.).x;
 a[i]+=vec2(w*smoothstep(.00024,.0013,d)*(1.-.77*smoothstep(.02,.22,d)),w);
}""")
def ao(pts,nrm,ix):
 v=(pts-(pts.min(0)+pts.max(0))/2)*(1.96/np.linalg.norm(np.ptp(pts,axis=0)))
 v4=lambda a:np.column_stack([a,np.zeros(len(a))]).astype('f4').tobytes()
 b=ctx.buffer(v4(v));n=ctx.buffer(v4(nrm));i=ctx.buffer(ix.tobytes());a=ctx.buffer(np.zeros((len(v),2),'f4').tobytes())
 for k,buf in enumerate([b,n,a]):buf.bind_to_storage_buffer(k)
 vao=ctx.vertex_array(prog,[(b,'3f 4x','p')],index_buffer=i,index_element_size=ix.itemsize)
 ctx.enable_only(gl.DEPTH_TEST)
 fbo.use();depth.use(0)
 for k in range(72):
  theta=k*2.39996323
  z=1-(2*k+1)/72
  t=math.sqrt(1-z*z)
  c,s=math.cos(theta),math.sin(theta)
  R=np.array([[s,-c,0],[-c*z,-s*z,t],[-c*t,-s*t,-z]],'f4')
  for sh in [prog,comp]:sh['R'].write(R.T.copy().tobytes())
  fbo.clear();vao.render(gl.TRIANGLES);comp.run((len(v)+127)//128);ctx.memory_barrier()
 A=np.frombuffer(a.read(),dtype='f4').reshape(-1,2)
 val=np.clip(1.-A[:,0]/np.maximum(.001,A[:,1]),0.,1.)
 for obj in [b,n,i,a,vao]:obj.release()
 return np.round(val*255).astype('u1').tobytes()
def encode(raw):return base64.b64encode(raw).decode('ascii')
def parse(path):
 b=path.read_bytes()
 size=int.from_bytes(b[12:16],'little');off=28+size
 j=json.loads(b[20:20+size])
 views=j['bufferViews']
 def read(id,dtype='f4',n=3):
  v=views[id];return np.frombuffer(b,dtype=dtype,offset=off+v.get('byteOffset',0),count=v['byteLength']//np.dtype(dtype).itemsize).reshape(-1,n)
 pts=read(0); normals=read(1); ix=read(5,'u2' if j['accessors'][5]['componentType']==5123 else 'u4',1)
 end=off+views[6]['byteOffset']
 raw=b[:end]
 # Rebuild downloadable files using the same two maps, verify byte equality.
 restored=bytearray(len(b));restored[:end]=raw
 for im in j['images']:
  v=views[im['bufferView']];pos=off+v['byteOffset'];restored[pos:pos+v['byteLength']]=(src/'PBR'/(im['name']+'.png')).read_bytes()
 assert restored==b
 return raw+ao(pts,normals,ix)
for idx,m in enumerate(data):
 id=m['id'];f=out/(id+'.json')

 print(idx,id,flush=True)
 a=Image.open(src/'Bilder'/(id+'.png')).convert('RGBA')
 a=a.crop(a.getchannel('A').point(lambda x:255 if x>20 else 0).getbbox());a.thumbnail((700,576),Image.Resampling.LANCZOS)
 bin=io.BytesIO();a.save(bin,'WEBP',method=5,quality=91)
 mesh=[encode(gzip.compress(parse(src/'GLB'/('LOD'+str(i))/(id+'.glb')),compresslevel=5,mtime=0)) for i in [0,1]]
 f.write_text(json.dumps(dict(preview=encode(bin.getvalue()),mesh=mesh)),'utf8')
print('verified 100 downloads')

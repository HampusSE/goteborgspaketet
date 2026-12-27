"""Count ambiguous visible pixels by reversing submission order with the same depth test."""
from pathlib import Path
import numpy as np,moderngl as gl
import json,sys,math,os
root=Path(sys.argv[1])
ctx=gl.create_standalone_context(require=330)
prog=ctx.program(vertex_shader="""#version 330
in vec3 p;uniform mat3 R;void main(){gl_Position=vec4(R*p,1);}
""",fragment_shader="""#version 330
uniform int reverse,n;
out float face;void main(){face=float(reverse==1?n-gl_PrimitiveID:1+gl_PrimitiveID);}
""")
res=int(os.getenv("RES","640"))
fbo=ctx.simple_framebuffer((res,res),components=1,dtype='f4')
ctx.enable_only(gl.DEPTH_TEST)
def inspect(file):
 b=file.read_bytes()
 size=int.from_bytes(b[12:16],'little');off=28+size;j=json.loads(b[20:20+size]);v=j['bufferViews']
 def read(k,d='f4',n=3):
  return np.frombuffer(b,d,offset=off+v[k].get('byteOffset',0),count=v[k]['byteLength']//np.dtype(d).itemsize).reshape(-1,n)
 orig=pos=read(0);idx=read(5,'u2' if j['accessors'][5]['componentType']==5123 else 'u4')
 pos=np.ascontiguousarray((pos-(pos.min(0)+pos.max(0))/2)*(1.90/np.linalg.norm(np.ptp(pos,axis=0))))
 fbo.use();prog['n'].value=len(idx)
 a=ctx.buffer(pos.tobytes());b1=ctx.buffer(idx.tobytes());b2=ctx.buffer(idx[::-1].tobytes())
 vaos=[ctx.vertex_array(prog,[(a,'3f','p')],index_buffer=i,index_element_size=idx.itemsize) for i in [b1,b2]]
 out=[]
 for el,r in [(-math.pi/2,0),(-1.35,.67),(-.83,1.21),(-.6,2.4),(-.35,4.45),(0,0),(0,math.pi/2),(0,math.pi),(0,math.pi*1.5),(.34,.62),(.43,3.8),(math.pi/2,0)]:
  c,s=math.cos(r),math.sin(r);u,v=math.sin(el),math.cos(el)
  R=np.array([[c,0,-s],[-u*s,v,-u*c],[-s*v,-u,-c*v]],'f4')
  R[:2]*=(.975/np.maximum(.001,np.max(np.abs(pos@R[:2].T),axis=0)))[:,None]
  prog['R'].write(R.T.copy().tobytes())
  pics=[]
  for k,o in enumerate(vaos):
   fbo.clear();prog['reverse'].value=k;o.render(gl.TRIANGLES);pics.append(np.frombuffer(fbo.read(components=1,dtype='f4'),dtype='f4'))
  diff=pics[0]!=pics[1]
  tied=int(np.count_nonzero(diff));shared=0
  if tied:
   ab,num=np.unique(np.stack((pics[0][diff],pics[1][diff]),axis=1).astype(int)-1,return_counts=True,axis=0)
   tri=orig[idx[ab]]
   same=np.all(abs(tri[:,0,:,None,:]-tri[:,1,None,:,:])<1e-6,axis=-1).any(axis=-1).sum(axis=-1)
   normals=np.cross(tri[:,:,1]-tri[:,:,0],tri[:,:,2]-tri[:,:,0])
   lens=np.linalg.norm(normals,axis=-1)
   cosine=np.abs((normals[:,0]*normals[:,1]).sum(axis=1))/np.maximum(lens[:,0]*lens[:,1],1e-24)
   shared=int(num[(same==2)&(cosine<.99999)].sum())
  out.append([tied,int(np.count_nonzero(pics[0])),shared])
 for o in vaos+[a,b1,b2]:o.release()
 return out
rep={}
for f in sorted(root.glob('GLB/*/*.glb')):
 k=f.parent.name+'/'+f.stem;rep[k]=inspect(f)
Path(sys.argv[2]).write_text(json.dumps(rep),'utf8')
for end in [5,12]:
 pairs={k:sum(l[0] for l in v[:end]) for k,v in rep.items()}
 print('views',end,'models',len(pairs),'ambiguous',sum(pairs.values()),'worst',sorted(pairs.items(),key=lambda z:-z[1])[:12])

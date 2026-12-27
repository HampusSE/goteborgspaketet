"""LOD1 • rasterize polygon identifiers from the outside with a depth buffer."""
import moderngl as gl
import numpy as np
from math import *
from mathutils import Vector
from functools import lru_cache

@lru_cache(None)
def device():
    ctx=gl.create_standalone_context(require=330)
    prog=ctx.program(vertex_shader="""#version 330
    uniform mat4 view;
    in vec3 position;
    void main(){gl_Position=view*vec4(position,1.);}
    """,fragment_shader="""#version 330
    out float item;
    void main(){item=float(gl_PrimitiveID+1);}
    """)
    return ctx,prog

def visible(m):
    ctx,prog=device()
    m.calc_loop_triangles()
    a=np.empty(3*len(m.vertices),'f4')
    m.vertices.foreach_get('co',a)
    a=a.reshape(-1,3)
    ix=np.empty(3*len(m.loop_triangles),'i4')
    m.loop_triangles.foreach_get('vertices',ix)
    faces=np.empty(len(m.loop_triangles),'i4')
    m.loop_triangles.foreach_get('polygon_index',faces)
    # Work in local normalized space. Long objects need additional samples.
    center=(a.max(0)+a.min(0))/2
    span=np.ptp(a,axis=0)
    pts=(a-center)/span.max()
    size=640 if span.max()>80 else 384
    vbo=ctx.buffer(pts[ix].astype('f4').tobytes())
    vao=ctx.simple_vertex_array(prog,vbo,'position')
    fb=ctx.simple_framebuffer((size,size),components=1,dtype='f4')
    fb.use()
    ctx.enable_only(gl.DEPTH_TEST)
    used=np.zeros(len(faces)+1,bool)
    for el,n in [(0,12),(.59,9),(-.49,7),(1.19,5),(-1.12,4),(pi/2,1),(-pi/2,1)]:
        for i in range(n):
            angle=tau*i/n
            ray=Vector((cos(el)*cos(angle),cos(el)*sin(angle),sin(el)))
            M=np.eye(4,dtype='f4')
            M[:3,:3]=np.array(ray.to_track_quat('Z','Y').to_matrix()).T
            M[2]*=-1
            q=np.abs(pts@M[:2,:3].T).max(0)
            M[:2,:3]/=(np.maximum(q,.02)*1.01)[:,None]
            prog['view'].write(M.T.copy().tobytes())
            fb.clear()
            vao.render(gl.TRIANGLES)
            ids=np.frombuffer(fb.read(components=1,dtype='f4'),dtype='f4').astype(np.int32)
            used[ids]=True
    fb.release();vao.release();vbo.release()
    keep=np.zeros(len(m.polygons),bool)
    keep[faces[used[1:]]]=True
    assert keep.any()
    return keep

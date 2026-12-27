"""Remove coplanar overdraw before Blender creates attributes or LOD visibility.
Project only flat faces, keep visible cut-outs and original per-face materials.
"""
import numpy as np
import shapely as sh
from collections import defaultdict
def clean(verts,faces,colors):
    if not faces:return (verts,faces,colors)
    V=np.asarray(verts,dtype='f4').astype(float)
    start=np.array([len(f) for f in faces]);beg=np.cumsum(start)-start
    idx=np.fromiter((i for f in faces for i in f),dtype=np.int32)
    pos=V[idx]
    nextpos=np.roll(pos,-1,axis=0);nextpos[beg+start-1]=pos[beg]
    n=np.add.reduceat(np.cross(pos,nextpos),beg,axis=0)
    area=np.linalg.norm(n,axis=1)
    n/=np.maximum(area,1e-20)[:,None]
    axis=np.abs(n).argmax(1);direction=np.sign(n[np.arange(len(n)),axis])
    n*=direction[:,None]
    dist=np.einsum('ij,ij->i',pos[beg],n)
    dev=np.max([np.abs(np.add.reduceat(np.einsum('ij,ij->i',pos,np.repeat(n,start,axis=0)),beg)/start-dist)],axis=0)
    keys=np.column_stack([np.rint(n*1e5),np.rint(dist*1e5)]).astype('i8')
    unique,group,freq=np.unique(keys,axis=0,return_inverse=True,return_counts=True)
    group=group.ravel()
    ids=np.flatnonzero((freq[group]>1)&(dev<2e-6)&(area>1e-11))
    if not len(ids):return verts,faces,colors
    use=np.repeat((freq[group]>1)&(dev<2e-6)&(area>1e-11),start)
    a=np.repeat(axis[ids],start[ids]);q=pos[use];k=np.arange(len(q))
    xy=np.stack([q[k,(a+1)%3],q[k,(a+2)%3]],axis=1)
    order=np.repeat(np.arange(len(ids)),start[ids])
    xy[:,0]+=np.repeat(group[ids],start[ids])*(np.max(np.ptp(V,axis=0))*2+1)
    rings=sh.linearrings(xy,indices=order)
    polys=sh.polygons(rings)
    valid=sh.is_valid(polys)
    pairs=sh.STRtree(polys).query(polys)
    aa,bb=pairs
    ok=(aa<bb)&valid[aa]&valid[bb]&(group[ids[aa]]==group[ids[bb]])
    aa,bb=aa[ok],bb[ok]
    bounds=sh.bounds(polys)
    over=np.min(np.minimum(bounds[aa,2:],bounds[bb,2:])-np.maximum(bounds[aa,:2],bounds[bb,:2]),axis=1)>1e-7
    aa,bb=aa[over],bb[over]
    overlaps=sh.area(sh.intersection(polys[aa],polys[bb]))>1e-9
    cuts=defaultdict(list)
    bottom=V[:,2].min()
    def rank(i):
        j=ids[i]
        base=axis[j]==2 and abs(dist[j]-bottom)<1e-5
        return (colors[j].tag.startswith('@'), area[j] if base else -area[j], j)
    for i,j in zip(aa[overlaps],bb[overlaps]):
        if rank(i)>rank(j):i,j=j,i
        cuts[i].append(j)
    if not cuts:return verts,faces,colors
    skip=set();newf=[];newc=[];v=list(verts)
    for i,clips in cuts.items():
        j=ids[i]
        residual=sh.difference(polys[i],sh.union_all(polys[clips]))
        skip.add(j)
        if residual.area<1e-9:continue
        axis0=axis[j];axis1=(axis0+1)%3;axis2=(axis0+2)%3
        shift=group[j]*(np.max(np.ptp(V,axis=0))*2+1)
        for tri in sh.get_parts(sh.constrained_delaunay_triangles(residual)):
            if tri.area<1e-9:continue
            coords=[]
            for x,y in list(tri.exterior.coords)[:3]:
                p=[0.,0.,0.];p[axis1]=x-shift;p[axis2]=y
                p[axis0]=(dist[j]-n[j,axis1]*p[axis1]-n[j,axis2]*p[axis2])/n[j,axis0]
                coords.append(tuple(p))
            if (1 if tri.exterior.is_ccw else -1)!=direction[j]:coords.reverse()
            newf.append((len(v),len(v)+1,len(v)+2));v.extend(coords);newc.append(colors[j])
    f=[q for i,q in enumerate(faces) if i not in skip]+newf
    c=[q for i,q in enumerate(colors) if i not in skip]+newc
    imap={}
    f=[tuple(imap.setdefault(int(k),len(imap)) for k in q) for q in f]
    return [v[k] for k in imap],f,c

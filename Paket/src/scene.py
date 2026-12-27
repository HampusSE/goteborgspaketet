# A street scene composed of linked meshes, with factory-editable origins.
def place(prefix,x,y,z=0,a=0,scale=1):
    src=next(o for o in bpy.data.objects if o.asset_data and o['GBG_ID'].startswith(slug(prefix)))
    o=put('Vy • '+src.name,src.data)
    o.location=(x,y,z)
    o.scale=(scale,)*3
    o.rotation_euler.z=a
    return o
def slab(name,loc,sz,color):
    v=[tuple(p+x*s/2 for p,s,x in zip(loc,sz,k)) for k in cube]
    return put(name,make(name,v,cf,[color]*6))
slab('Diorama',(0,4.88,-.487),(48,24.56,.84),'#45575D')
slab('Granit',(0,4.88,-.135),(48.05,24.62,.16),'#807A73')
for x in [-18,-6,6,18]:
    for y in [-1.7,1.7]:place('Spårgata',x,y)
    place('Trottoar',x,5.4,.136)
    place('Trottoar',x,-5.4,.136,pi)
for x in [-12,12]:
    place('Kontaktledning',x,1.7)
    place('Kontaktledning',x,-1.7,0,pi)
for i,x in enumerate([-16,0,16]):place('Landshövdingehus · '+('Haga' if i==1 else 'Majorna'),x,12.12,.132)
for x in [-21,-8.25,8.48,20.36]:
    place('Lind',x,4.63,.136,x,.89+.1*sin(x))
for x in [-14,3,14]:
    place('Gatlykta',x,3.98,.136)
for x in [-10.54,5.87,18.16]:
    place('Parkbänk',x,4.97,.136)
place('Hållplats',10.92,-4.07,.136,.2)
place('Hållplats',-4.1,3.97,.136)
place('M29',.38,-1.7)
place('M1 · 15 ', -11.81,1.7,0,pi)
for x in [-19,-6.8,13.32,21]:place('Parkbänk',x,-6.42,.136,pi)
for x in [-22,-15.15,18.82]:place('Lind',x,-5.71,.136,x,.86)
for x in [-16,15.34,20.8]:place('Gatlykta',x,-6.92,.136)
slab('Körbana',(0,-12.47,-.15),(48,10.15,.282),'#656869')
for x in range(-23,24,4):
    slab('Mittlinje',(x,-10.73,0),(2,.106,.007),'#E8E2CD')
floor=ground()
floor.scale=(130,130,1);floor.location.z=-.909
sc.render.resolution_x=2100
sc.render.resolution_y=1180
sc.cycles.samples=36
cam.data.type='ORTHO'
cam.data.ortho_scale=28.3
v=Vector((.65,-1,.39)).normalized()
cam.rotation_euler=v.to_track_quat('Z','Y').to_euler()
cam.location=Vector((.1,.57,3.8))+v*67
key.rotation_euler=Vector((3,-6,8)).to_track_quat('Z','Y').to_euler()
key.data.energy=3.45
key.data.angle=.11
world.inputs[1].default_value=.79
for screen in bpy.data.screens:
    for area in screen.areas:
        if area.type=='VIEW_3D':
            space=area.spaces.active
            space.shading.color_type='VERTEX'
            space.shading.light='STUDIO'
            space.shading.show_cavity=True
            space.overlay.show_overlays=False
            space.region_3d.view_distance=26
            space.region_3d.view_location=(0,1,4)
            space.region_3d.view_rotation=cam.rotation_euler.to_quaternion()
            space.region_3d.view_perspective='CAMERA'
            space.region_3d.view_camera_zoom=10
render(out/'Sparvagnsgatan.png')

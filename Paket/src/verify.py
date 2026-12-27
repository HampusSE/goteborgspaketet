"""Read the built library, then import every exported GLB into a new factory file."""
from pathlib import Path
import bpy,sys,json
from mathutils import Vector
base=Path(sys.argv[1]).resolve()
assets=json.loads((base/'modeller.json').read_text('utf8'))
bpy.ops.wm.open_mainfile(filepath=str(base/'Blender/Goteborg.blend'))
catalogs=(base/'Blender/blender_assets.cats.txt').read_text('utf8')
found={o.name for o in bpy.data.objects if o.asset_data}
assert found=={a['name'] for a in assets},found.symmetric_difference({a['name'] for a in assets})
assert bpy.context.scene.camera and len(bpy.context.scene.objects)>10
for a in assets:
    o=bpy.data.objects[a['name']]
    assert o.data.uv_layers and len([n for n in o.data.materials[0].node_tree.nodes if n.type=="TEX_IMAGE" and n.image.packed_file])==2
    assert o.preview and o.preview.image_size[0]>=128
    assert o.asset_data.catalog_id in catalogs
    assert len(o.data.materials)==1 and o.data.color_attributes.get('Kulör')
    assert o.location.length==0 and o.scale[:]==(1.,1.,1.)
    assert (Vector(a['meters'])-o.dimensions).length<.003
    assert not o.data.validate(),a['id']
    assert a['triangles'][1]<a['triangles'][0]
print('ASSETS OK',len(assets))
bpy.ops.wm.read_factory_settings(use_empty=True)
for level in range(2):
    for a in assets:
        path=base/'GLB'/('LOD'+str(level))/(a['id']+'.glb')
        bpy.ops.import_scene.gltf(filepath=str(path),merge_vertices=False)
        o,=bpy.context.scene.objects
        assert o.type=='MESH' and len(o.data.color_attributes)>=1 and len(o.data.uv_layers)==1 and len(o.material_slots)==1,a['id']
        assert len(o.data.polygons)==a['triangles'][level],a['id']
        if not level:assert (Vector(a['meters'])-o.dimensions).length<.005,a['id']
        bpy.data.objects.remove(o,do_unlink=True)
print('IMPORT OK',2*len(assets))

import bpy
import mathutils
import math
import os

print("=== FIXING HEAD CENTER & FACE DECAL ===")

# 1. Center Head in X and Y
head = bpy.data.objects.get("Head")
if head:
    # Compute center of head mesh vertices
    verts = head.data.vertices
    min_x = min(v.co.x for v in verts)
    max_x = max(v.co.x for v in verts)
    min_y = min(v.co.y for v in verts)
    max_y = max(v.co.y for v in verts)
    min_z = min(v.co.z for v in verts)
    
    offset_x = (min_x + max_x) / 2.0
    offset_y = (min_y + max_y) / 2.0
    # Head height offset: we want bottom of head at z=0 (sits on torso at z=4.0)
    offset_z = min_z
    
    for v in verts:
        v.co.x -= offset_x
        v.co.y -= offset_y
        v.co.z -= offset_z
    head.data.update()
    
    head.location = (0.0, 0.0, 4.0)
    head.rotation_euler = (0.0, 0.0, 0.0)
    head.scale = (1.0, 1.0, 1.0)
    print(f"Head centered! New bbox: X=[{min(v.co.x for v in verts):.2f}, {max(v.co.x for v in verts):.2f}], Y=[{min(v.co.y for v in verts):.2f}, {max(v.co.y for v in verts):.2f}], Z=[{min(v.co.z for v in verts):.2f}, {max(v.co.z for v in verts):.2f}]")

# 2. Fix or Create Face_Decal
decal = bpy.data.objects.get("Face_Decal")
if decal:
    bpy.data.objects.remove(decal, do_unlink=True)

# Build a clean quad mesh for Face_Decal
mesh = bpy.data.meshes.new("Face_Decal_Mesh")
# Normal facing -Y (toward front / viewer)
# Vertices in local space: X in [-0.35, +0.35], Y = 0, Z in [-0.35, +0.35]
# Winding order counter-clockwise when viewed from -Y:
# Looking from -Y (front): left is +X, right is -X... wait!
# In Blender: +X is Baller's left (viewer's right). -X is Baller's right (viewer's left).
# So looking at Baller's face from the front (-Y):
# Bottom-left of face (viewer's left) is -X, bottom-right (viewer's right) is +X.
# Bottom-left: (-0.35, 0, -0.35) -> UV (0, 0)
# Bottom-right: (+0.35, 0, -0.35) -> UV (1, 0)
# Top-right: (+0.35, 0, +0.35) -> UV (1, 1)
# Top-left: (-0.35, 0, +0.35) -> UV (0, 1)
verts = [
    mathutils.Vector((-0.35, 0.0, -0.35)), # 0: bottom-left
    mathutils.Vector(( 0.35, 0.0, -0.35)), # 1: bottom-right
    mathutils.Vector(( 0.35, 0.0,  0.35)), # 2: top-right
    mathutils.Vector((-0.35, 0.0,  0.35)), # 3: top-left
]
# Face polygon: [0, 1, 2, 3] gives normal pointing toward -Y
# Check cross product: (v1-v0) x (v3-v0) = (0.7, 0, 0) x (0, 0, 0.7) = (0, -0.49, 0) -> normal points -Y!
faces = [[0, 1, 2, 3]]
mesh.from_pydata(verts, [], faces)
mesh.update()

# Add UVs
uv_layer = mesh.uv_layers.new(name="UVMap")
# In loop order [0, 1, 2, 3]:
uvs = [(0.0, 0.0), (1.0, 0.0), (1.0, 1.0), (0.0, 1.0)]
for i, loop in enumerate(mesh.loops):
    uv_layer.data[loop.index].uv = uvs[i]

decal = bpy.data.objects.new("Face_Decal", mesh)
bpy.context.collection.objects.link(decal)

# Position in world:
# Head front surface at center is at Y = -0.60.
# Place decal at Y = -0.605 (0.005 in front of head)
# Head Z is [4.0, 5.2], mid-height is 4.60.
decal.location = (0.0, -0.605, 4.60)
decal.rotation_euler = (0.0, 0.0, 0.0)
decal.scale = (1.0, 1.0, 1.0)

# Parent to Head
decal.parent = head
decal.matrix_parent_inverse = head.matrix_world.inverted()

# Setup Material with check_it_face_transparent.png
tex_path = r"C:\dev stuff\projects\game_dev\check_it_face_transparent.png"
if not os.path.exists(tex_path):
    print("WARNING: texture not found at", tex_path)

mat = bpy.data.materials.get("Baller_Face_Decal")
if not mat:
    mat = bpy.data.materials.new("Baller_Face_Decal")
mat.use_nodes = True
tree = mat.node_tree
tree.nodes.clear()

node_out = tree.nodes.new('ShaderNodeOutputMaterial')
node_out.location = (300, 0)

node_bsdf = tree.nodes.new('ShaderNodeBsdfPrincipled')
node_bsdf.location = (0, 0)
node_bsdf.inputs['Roughness'].default_value = 0.8

# Texture node
node_tex = tree.nodes.new('ShaderNodeTexImage')
node_tex.location = (-350, 0)
node_tex.image = bpy.data.images.load(tex_path)

tree.links.new(node_tex.outputs['Color'], node_bsdf.inputs['Base Color'])
tree.links.new(node_tex.outputs['Alpha'], node_bsdf.inputs['Alpha'])
tree.links.new(node_bsdf.outputs['BSDF'], node_out.inputs['Surface'])

# Set blend mode for transparency
if hasattr(mat, 'blend_method'):
    mat.blend_method = 'BLEND'
if hasattr(mat, 'shadow_method'):
    mat.shadow_method = 'NONE'

decal.data.materials.clear()
decal.data.materials.append(mat)

# 3. Setup Camera for crisp render of the full Baller
# Remove existing cameras and lights
for o in list(bpy.data.objects):
    if o.type in ('CAMERA', 'LIGHT'):
        bpy.data.objects.remove(o, do_unlink=True)

# Sun Light
light_data = bpy.data.lights.new(name="Sun", type='SUN')
light_data.energy = 4.0
light_obj = bpy.data.objects.new(name="Sun", object_data=light_data)
bpy.context.collection.objects.link(light_obj)
light_obj.rotation_euler = (math.radians(50), math.radians(20), math.radians(25))

# Fill Light
fill_data = bpy.data.lights.new(name="Fill", type='SUN')
fill_data.energy = 2.0
fill_obj = bpy.data.objects.new(name="Fill", object_data=fill_data)
bpy.context.collection.objects.link(fill_obj)
fill_obj.rotation_euler = (math.radians(20), math.radians(-30), math.radians(-120))

cam_data = bpy.data.cameras.new("Cam")
cam_obj = bpy.data.objects.new("Cam", cam_data)
bpy.context.collection.objects.link(cam_obj)
bpy.context.scene.camera = cam_obj

# Workbench / EEVEE fast render
bpy.context.scene.render.engine = 'BLENDER_EEVEE'
bpy.context.scene.render.resolution_x = 900
bpy.context.scene.render.resolution_y = 900

# Render 1: Front Full Body
cam_obj.location = (0.0, -8.0, 2.7)
cam_obj.rotation_euler = (math.radians(90), 0, 0)
bpy.context.scene.render.filepath = r"C:\dev stuff\projects\game_dev\verify_full_front.png"
bpy.ops.render.render(write_still=True)
print("Rendered verify_full_front.png")

# Render 2: Back Full Body (verify NO decal on back!)
cam_obj.location = (0.0, 8.0, 2.7)
cam_obj.rotation_euler = (math.radians(90), 0, math.radians(180))
bpy.context.scene.render.filepath = r"C:\dev stuff\projects\game_dev\verify_full_back.png"
bpy.ops.render.render(write_still=True)
print("Rendered verify_full_back.png")

# Render 3: Front 3/4 Dynamic Angle
cam_obj.location = (3.5, -6.5, 3.8)
cam_obj.rotation_euler = (math.radians(80), 0, math.radians(28))
bpy.context.scene.render.filepath = r"C:\dev stuff\projects\game_dev\verify_dynamic_34.png"
bpy.ops.render.render(write_still=True)
print("Rendered verify_dynamic_34.png")

# Render 4: Head Close-up
cam_obj.location = (0.0, -2.5, 4.6)
cam_obj.rotation_euler = (math.radians(90), 0, 0)
bpy.context.scene.render.filepath = r"C:\dev stuff\projects\game_dev\verify_face_closeup.png"
bpy.ops.render.render(write_still=True)
print("Rendered verify_face_closeup.png")

# Save baller.blend
bpy.ops.wm.save_mainfile(filepath=r"C:\Users\veerg\blender files\baller.blend")
import shutil
shutil.copy2(r"C:\Users\veerg\blender files\baller.blend", r"C:\dev stuff\projects\game_dev\baller.blend")
print("Successfully updated and saved both baller.blend files!")

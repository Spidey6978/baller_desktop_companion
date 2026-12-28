import bpy
import mathutils
import math
import os
import shutil

print("=== APPLYING CLEAN FACE DECAL ===")

head = bpy.data.objects.get("Head")
assert head is not None

# Remove existing Face_Decal if any
old_decal = bpy.data.objects.get("Face_Decal")
if old_decal:
    bpy.data.objects.remove(old_decal, do_unlink=True)

# Build quad mesh in local space
# Local space:
# Centered at (0, 0, 0)
# X in [-0.35, +0.35]
# Y = 0.0
# Z in [-0.35, +0.35]
mesh = bpy.data.meshes.new("Face_Decal_Mesh")
verts = [
    mathutils.Vector((-0.35, 0.0, -0.35)), # 0: bottom-left
    mathutils.Vector(( 0.35, 0.0, -0.35)), # 1: bottom-right
    mathutils.Vector(( 0.35, 0.0,  0.35)), # 2: top-right
    mathutils.Vector((-0.35, 0.0,  0.35)), # 3: top-left
]
# Face polygon [0, 1, 2, 3] normal points towards -Y
faces = [[0, 1, 2, 3]]
mesh.from_pydata(verts, [], faces)
mesh.update()

# Add UVMap
uv_layer = mesh.uv_layers.new(name="UVMap")
# In loop order [0, 1, 2, 3]:
# UV coords:
# bottom-left: (0, 0)
# bottom-right: (1, 0)
# top-right: (1, 1)
# top-left: (0, 1)
uvs = [(0.0, 0.0), (1.0, 0.0), (1.0, 1.0), (0.0, 1.0)]
for i, loop in enumerate(mesh.loops):
    uv_layer.data[loop.index].uv = uvs[i]

decal = bpy.data.objects.new("Face_Decal", mesh)
bpy.context.collection.objects.link(decal)

# Parent to Head:
# Head local coordinates:
# Head is centered at (0, 0) in X, Y, and Z goes from 0.0 to 1.2.
# So front of head is Y = -0.6015.
# Mid-height of head is Z = 0.60.
# Local position relative to Head: (0.0, -0.605, 0.60)
decal.parent = head
decal.location = (0.0, -0.605, 0.60)
decal.rotation_euler = (0.0, 0.0, 0.0)
decal.scale = (1.0, 1.0, 1.0)
decal.matrix_parent_inverse = mathutils.Matrix.Identity(4)

# Create Material
tex_path = r"C:\dev stuff\projects\game_dev\check_it_face_clean_transparent.png"
assert os.path.exists(tex_path)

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
# Set base color to black so the markings are dark black
node_bsdf.inputs['Base Color'].default_value = (0.0, 0.0, 0.0, 1.0)

node_tex = tree.nodes.new('ShaderNodeTexImage')
node_tex.location = (-350, 0)
node_tex.image = bpy.data.images.load(tex_path)

# Connect alpha to alpha
tree.links.new(node_tex.outputs['Alpha'], node_bsdf.inputs['Alpha'])
tree.links.new(node_bsdf.outputs['BSDF'], node_out.inputs['Surface'])

# Set transparency settings
if hasattr(mat, 'blend_method'):
    mat.blend_method = 'CLIP'
if hasattr(mat, 'alpha_threshold'):
    mat.alpha_threshold = 0.3
if hasattr(mat, 'shadow_method'):
    mat.shadow_method = 'NONE'

decal.data.materials.clear()
decal.data.materials.append(mat)

# Setup Render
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

bpy.context.scene.render.engine = 'BLENDER_EEVEE'
bpy.context.scene.render.resolution_x = 900
bpy.context.scene.render.resolution_y = 900

# 1: Close-up of Head & Face
cam_obj.location = (0.0, -2.5, 4.6)
cam_obj.rotation_euler = (math.radians(90), 0, 0)
bpy.context.scene.render.filepath = r"C:\dev stuff\projects\game_dev\verify_face_final.png"
bpy.ops.render.render(write_still=True)
print("Rendered verify_face_final.png")

# 2: Full Body Front View
cam_obj.location = (0.0, -8.0, 2.7)
cam_obj.rotation_euler = (math.radians(90), 0, 0)
bpy.context.scene.render.filepath = r"C:\dev stuff\projects\game_dev\verify_full_final.png"
bpy.ops.render.render(write_still=True)
print("Rendered verify_full_final.png")

# 3: Full Body Back View (Proves decal does NOT wrap to back!)
cam_obj.location = (0.0, 8.0, 2.7)
cam_obj.rotation_euler = (math.radians(90), 0, math.radians(180))
bpy.context.scene.render.filepath = r"C:\dev stuff\projects\game_dev\verify_back_final.png"
bpy.ops.render.render(write_still=True)
print("Rendered verify_back_final.png")

# 4: Dynamic 3/4 Perspective View
cam_obj.location = (3.5, -6.5, 3.8)
cam_obj.rotation_euler = (math.radians(80), 0, math.radians(28))
bpy.context.scene.render.filepath = r"C:\dev stuff\projects\game_dev\verify_dynamic_final.png"
bpy.ops.render.render(write_still=True)
print("Rendered verify_dynamic_final.png")

# Save baller.blend in user blender files and synced project
bpy.ops.wm.save_mainfile(filepath=r"C:\Users\veerg\blender files\baller.blend")
shutil.copy2(r"C:\Users\veerg\blender files\baller.blend", r"C:\dev stuff\projects\game_dev\baller.blend")
print("Saved both baller.blend files successfully!")

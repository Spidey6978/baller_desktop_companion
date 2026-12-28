import bpy
import mathutils
import math
import shutil

print("=== UPDATING COLORS AND DECAL SIZE ===")

# 1. Update Materials to Canonical Roblox Colors
# Baller_Red: punchy, saturated Roblox red
mat_red = bpy.data.materials.get("Baller_Red")
if mat_red and mat_red.node_tree:
    bsdf = mat_red.node_tree.nodes.get("Principled BSDF")
    if bsdf:
        # Saturated vibrant red (sRGB ~ #D41A1A -> Linear ~ 0.65, 0.01, 0.01)
        bsdf.inputs['Base Color'].default_value = (0.75, 0.015, 0.010, 1.0)
        bsdf.inputs['Roughness'].default_value = 0.45

# Baller_Yellow: iconic vibrant Roblox bright yellow (#F5CD2F -> Linear ~ 0.91, 0.61, 0.027)
mat_yellow = bpy.data.materials.get("Baller_Yellow")
if mat_yellow and mat_yellow.node_tree:
    bsdf = mat_yellow.node_tree.nodes.get("Principled BSDF")
    if bsdf:
        bsdf.inputs['Base Color'].default_value = (0.92, 0.61, 0.025, 1.0)
        bsdf.inputs['Roughness'].default_value = 0.45

# Baller_Slate: Baller's iconic dark charcoal / black pants
mat_slate = bpy.data.materials.get("Baller_Slate")
if mat_slate and mat_slate.node_tree:
    bsdf = mat_slate.node_tree.nodes.get("Principled BSDF")
    if bsdf:
        bsdf.inputs['Base Color'].default_value = (0.015, 0.018, 0.022, 1.0)
        bsdf.inputs['Roughness'].default_value = 0.50

# Dodgeball: Vibrant dodgeball rubber red with slight sheen
dodgeball = bpy.data.objects.get("Dodgeball")
mat_ball = bpy.data.materials.get("Baller_Ball")
if not mat_ball:
    mat_ball = bpy.data.materials.new("Baller_Ball")
    mat_ball.use_nodes = True
if mat_ball and mat_ball.node_tree:
    bsdf = mat_ball.node_tree.nodes.get("Principled BSDF")
    if bsdf:
        bsdf.inputs['Base Color'].default_value = (0.85, 0.02, 0.02, 1.0)
        bsdf.inputs['Roughness'].default_value = 0.28
if dodgeball:
    dodgeball.data.materials.clear()
    dodgeball.data.materials.append(mat_ball)

# 2. Resize Face_Decal Quad
decal = bpy.data.objects.get("Face_Decal")
if decal:
    # Scale the vertices to 1.05 x 1.05 (span head width 1.2 nicely)
    # Local coordinates: X in [-0.50, +0.50], Z in [-0.50, +0.50]
    # In local space:
    mesh = decal.data
    verts = mesh.vertices
    # 4 vertices: bottom-left, bottom-right, top-right, top-left
    size = 0.52
    # Adjust position slightly up/down for ideal eye-level
    verts[0].co = mathutils.Vector((-size, 0.0, -size + 0.02))
    verts[1].co = mathutils.Vector(( size, 0.0, -size + 0.02))
    verts[2].co = mathutils.Vector(( size, 0.0,  size + 0.02))
    verts[3].co = mathutils.Vector((-size, 0.0,  size + 0.02))
    mesh.update()
    print("Resized Face_Decal quad to size:", size * 2)

# 3. Render a verification snapshot
cam = bpy.data.objects.get("Cam")
cam.location = (2.2, -6.0, 3.2)
cam.rotation_euler = (math.radians(80), 0, math.radians(20))

bpy.context.scene.render.filepath = r"C:\dev stuff\projects\game_dev\verify_updated_appearance.png"
bpy.ops.render.render(write_still=True)
print("Rendered verify_updated_appearance.png")

# Also close-up of face
cam.location = (0.0, -2.5, 4.6)
cam.rotation_euler = (math.radians(90), 0, 0)
bpy.context.scene.render.filepath = r"C:\dev stuff\projects\game_dev\verify_updated_face.png"
bpy.ops.render.render(write_still=True)
print("Rendered verify_updated_face.png")

# Reset camera to front full body
cam.location = (0.0, -8.0, 2.7)
cam.rotation_euler = (math.radians(90), 0, 0)

# Save blend files
bpy.ops.wm.save_mainfile(filepath=r"C:\Users\veerg\blender files\baller.blend")
shutil.copy2(r"C:\Users\veerg\blender files\baller.blend", r"C:\dev stuff\projects\game_dev\baller.blend")

# Re-export GLB with updated colors and decal
bpy.ops.export_scene.gltf(
    filepath=r"C:\dev stuff\projects\game_dev\baller.glb",
    export_format='GLB',
    export_animation_mode='NLA_TRACKS'
)
print("Updated blend and glb files successfully!")

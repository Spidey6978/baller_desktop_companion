import bpy
import mathutils
import math
import shutil

print("=== INSPECTING BALLER.BLEND ===")
for obj in bpy.data.objects:
    parent_name = obj.parent.name if obj.parent else "None"
    print(f"Object: {obj.name:15} | Type: {obj.type:8} | Parent: {parent_name:12} | Loc: {tuple(round(x, 2) for x in obj.location)} | Dim: {tuple(round(x, 2) for x in obj.dimensions)}")
    if obj.type == 'MESH':
        print(f"   Mesh: verts={len(obj.data.vertices)}, polys={len(obj.data.polygons)}, mats={[m.name for m in obj.data.materials if m]}")

# Setup Camera and Lighting for verification renders
# Remove existing cameras and lights
for o in list(bpy.data.objects):
    if o.type in ('CAMERA', 'LIGHT'):
        bpy.data.objects.remove(o, do_unlink=True)

# Sun Light
light_data = bpy.data.lights.new(name="Sun", type='SUN')
light_data.energy = 3.0
light_obj = bpy.data.objects.new(name="Sun", object_data=light_data)
bpy.context.collection.objects.link(light_obj)
light_obj.rotation_euler = (math.radians(45), math.radians(20), math.radians(30))

# Fill Light from opposite side
fill_data = bpy.data.lights.new(name="Fill", type='SUN')
fill_data.energy = 1.5
fill_obj = bpy.data.objects.new(name="Fill", object_data=fill_data)
bpy.context.collection.objects.link(fill_obj)
fill_obj.rotation_euler = (math.radians(-30), math.radians(-30), math.radians(-150))

cam_data = bpy.data.cameras.new("TestCam")
cam_obj = bpy.data.objects.new("TestCam", cam_data)
bpy.context.collection.objects.link(cam_obj)
bpy.context.scene.camera = cam_obj

bpy.context.scene.render.resolution_x = 800
bpy.context.scene.render.resolution_y = 800
bpy.context.scene.render.film_transparent = False

# Render 1: Front 3/4 View
cam_obj.location = (2.5, -6.0, 4.0)
cam_obj.rotation_euler = (math.radians(78), 0, math.radians(22))
bpy.context.scene.render.filepath = r"C:\dev stuff\projects\game_dev\verify_front_34.png"
bpy.ops.render.render(write_still=True)
print("Rendered verify_front_34.png")

# Render 2: Back 3/4 View (to verify decal doesn't bleed/wrap to back!)
cam_obj.location = (-2.5, 6.0, 4.0)
cam_obj.rotation_euler = (math.radians(102), 0, math.radians(202))
bpy.context.scene.render.filepath = r"C:\dev stuff\projects\game_dev\verify_back_34.png"
bpy.ops.render.render(write_still=True)
print("Rendered verify_back_34.png")

# Render 3: Close-up of Head & Face
cam_obj.location = (0.0, -2.5, 4.6)
cam_obj.rotation_euler = (math.radians(90), 0, 0)
bpy.context.scene.render.filepath = r"C:\dev stuff\projects\game_dev\verify_head_closeup.png"
bpy.ops.render.render(write_still=True)
print("Rendered verify_head_closeup.png")

# Also copy baller.blend to game_dev
shutil.copy2(r"C:\Users\veerg\blender files\baller.blend", r"C:\dev stuff\projects\game_dev\baller.blend")
print("Synced baller.blend to project directory!")

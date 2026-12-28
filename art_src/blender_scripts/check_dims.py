import bpy
import mathutils
import math

print("=== CHECKING ALL OBJECTS ===")
for obj in bpy.data.objects:
    if obj.type == 'MESH':
        bbox_world = [obj.matrix_world @ mathutils.Vector(b) for b in obj.bound_box]
        min_x = min(v.x for v in bbox_world)
        max_x = max(v.x for v in bbox_world)
        min_y = min(v.y for v in bbox_world)
        max_y = max(v.y for v in bbox_world)
        min_z = min(v.z for v in bbox_world)
        max_z = max(v.z for v in bbox_world)
        print(f"{obj.name:15}: X=[{min_x:+.2f}, {max_x:+.2f}] Y=[{min_y:+.2f}, {max_y:+.2f}] Z=[{min_z:+.2f}, {max_z:+.2f}]")
        print(f"   Origin: {tuple(round(x, 2) for x in obj.location)}, Rot: {tuple(round(math.degrees(x), 1) for x in obj.rotation_euler)}")

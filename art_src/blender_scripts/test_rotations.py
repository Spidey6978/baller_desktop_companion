import bpy
import mathutils
import math

print("=== TESTING LIMB ROTATIONS AND RIGGING ===")

# Save current rest transforms so we can reset
rest_transforms = {}
for name in ["Head", "Left_Arm", "Right_Arm", "Left_Leg", "Right_Leg", "Torso"]:
    obj = bpy.data.objects.get(name)
    if obj:
        rest_transforms[name] = (tuple(obj.location), tuple(obj.rotation_euler))

# Test 1: Classic Roblox Idle Pose (Arms down at sides)
# In T-pose, Left_Arm points +X from shoulder (1.0, 0, 4.0).
# To drop it down to the side (pointing -Z):
# Rotate -85 degrees around Y-axis!
# Right_Arm points -X from shoulder (-1.0, 0, 4.0).
# To drop it down to the side (pointing -Z):
# Rotate +85 degrees around Y-axis!
left_arm = bpy.data.objects.get("Left_Arm")
right_arm = bpy.data.objects.get("Right_Arm")
left_leg = bpy.data.objects.get("Left_Leg")
right_leg = bpy.data.objects.get("Right_Leg")
head = bpy.data.objects.get("Head")

# Pose Idle
left_arm.rotation_euler = (0.0, math.radians(-85), 0.0)
right_arm.rotation_euler = (0.0, math.radians(85), 0.0)
bpy.context.scene.render.filepath = r"C:\dev stuff\projects\game_dev\test_pose_idle.png"
bpy.ops.render.render(write_still=True)
print("Rendered test_pose_idle.png")

# Test 2: Classic Roblox Walk Pose (Arms and legs swinging on X axis)
# Left arm forward (+30° X), right arm back (-30° X)
# Left leg back (-30° X), right leg forward (+30° X)
# Note: Since arms are down by sides (Y=±85°), swinging them forward in Roblox is local Z or global X.
# In T-pose, rotating arms around Z-axis swings them forward/backward!
# Left arm (+X): rotate +35° around Z -> swings forward!
# Right arm (-X): rotate -35° around Z -> swings backward!
# Legs (pointing down -Z): rotate around X-axis swings forward/back!
# Left leg: -30° around X -> swings backward
# Right leg: +30° around X -> swings forward
# Head: rotated +15° around Z (looking slightly left)
left_arm.rotation_euler = (0.0, math.radians(-70), math.radians(35))
right_arm.rotation_euler = (0.0, math.radians(70), math.radians(-35))
left_leg.rotation_euler = (math.radians(-30), 0.0, 0.0)
right_leg.rotation_euler = (math.radians(30), 0.0, 0.0)
head.rotation_euler = (0.0, 0.0, math.radians(20))

# Framing camera for walk pose
cam = bpy.data.objects.get("Cam")
cam.location = (4.0, -7.0, 3.2)
cam.rotation_euler = (math.radians(78), 0, math.radians(28))

bpy.context.scene.render.filepath = r"C:\dev stuff\projects\game_dev\test_pose_walk.png"
bpy.ops.render.render(write_still=True)
print("Rendered test_pose_walk.png")

# Reset back to pristine T-pose
for name, (loc, rot) in rest_transforms.items():
    obj = bpy.data.objects.get(name)
    if obj:
        obj.location = loc
        obj.rotation_euler = rot

# Reset camera
cam.location = (0.0, -8.0, 2.7)
cam.rotation_euler = (math.radians(90), 0, 0)

# Save pristine T-pose in baller.blend
bpy.ops.wm.save_mainfile(filepath=r"C:\Users\veerg\blender files\baller.blend")
import shutil
shutil.copy2(r"C:\Users\veerg\blender files\baller.blend", r"C:\dev stuff\projects\game_dev\baller.blend")
print("Reset to pristine T-pose and saved!")

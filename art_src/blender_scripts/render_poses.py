import bpy
import mathutils
import math
import shutil

left_arm = bpy.data.objects.get("Left_Arm")
right_arm = bpy.data.objects.get("Right_Arm")
left_leg = bpy.data.objects.get("Left_Leg")
right_leg = bpy.data.objects.get("Right_Leg")
head = bpy.data.objects.get("Head")
cam = bpy.data.objects.get("Cam")

# Full body camera framing
cam.location = (3.5, -7.5, 3.2)
cam.rotation_euler = (math.radians(78), 0, math.radians(25))

# Pose 1: Classic Idle (arms down at sides, ball held naturally)
# Left Arm (+X): rotate +85° around Y drops it down!
# Right Arm (-X): rotate -85° around Y drops it down!
left_arm.rotation_euler = (0.0, math.radians(85), 0.0)
right_arm.rotation_euler = (0.0, math.radians(-85), 0.0)
head.rotation_euler = (0.0, 0.0, 0.0)
left_leg.rotation_euler = (0.0, 0.0, 0.0)
right_leg.rotation_euler = (0.0, 0.0, 0.0)

bpy.context.scene.render.filepath = r"C:\dev stuff\projects\game_dev\verify_idle_pose.png"
bpy.ops.render.render(write_still=True)
print("Rendered verify_idle_pose.png")

# Pose 2: Signature Roblox Walk
left_arm.rotation_euler = (math.radians(-30), math.radians(85), 0.0)
right_arm.rotation_euler = (math.radians(30), math.radians(-85), 0.0)
left_leg.rotation_euler = (math.radians(30), 0.0, 0.0)
right_leg.rotation_euler = (math.radians(-30), 0.0, 0.0)
head.rotation_euler = (0.0, 0.0, math.radians(15))

bpy.context.scene.render.filepath = r"C:\dev stuff\projects\game_dev\verify_walk_pose.png"
bpy.ops.render.render(write_still=True)
print("Rendered verify_walk_pose.png")

# Reset to T-pose
left_arm.rotation_euler = (0.0, 0.0, 0.0)
right_arm.rotation_euler = (0.0, 0.0, 0.0)
head.rotation_euler = (0.0, 0.0, 0.0)
left_leg.rotation_euler = (0.0, 0.0, 0.0)
right_leg.rotation_euler = (0.0, 0.0, 0.0)

# Front T-pose camera
cam.location = (0.0, -8.0, 2.7)
cam.rotation_euler = (math.radians(90), 0, 0)

# Save both blend files
bpy.ops.wm.save_mainfile(filepath=r"C:\Users\veerg\blender files\baller.blend")
shutil.copy2(r"C:\Users\veerg\blender files\baller.blend", r"C:\dev stuff\projects\game_dev\baller.blend")
print("Saved both baller.blend in clean T-pose!")

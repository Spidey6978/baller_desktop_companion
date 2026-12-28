import bpy
import mathutils
import math
import shutil

print("=== BAKING BASELINE R6 ANIMATIONS ===")

# Ensure we are in object mode
if bpy.context.active_object and bpy.context.active_object.mode != 'OBJECT':
    bpy.ops.object.mode_set(mode='OBJECT')

torso = bpy.data.objects.get("Torso")
head = bpy.data.objects.get("Head")
left_arm = bpy.data.objects.get("Left_Arm")
right_arm = bpy.data.objects.get("Right_Arm")
left_leg = bpy.data.objects.get("Left_Leg")
right_leg = bpy.data.objects.get("Right_Leg")
ball = bpy.data.objects.get("Dodgeball")

animated_objs = [torso, head, left_arm, right_arm, left_leg, right_leg]

# Helper to reset to rest T-pose
def reset_to_tpose():
    torso.location = (0.0, 0.0, 3.0)
    torso.rotation_euler = (0.0, 0.0, 0.0)
    head.location = (0.0, 0.0, 4.0)
    head.rotation_euler = (0.0, 0.0, 0.0)
    left_arm.location = (1.0, 0.0, 4.0)
    left_arm.rotation_euler = (0.0, 0.0, 0.0)
    right_arm.location = (-1.0, 0.0, 4.0)
    right_arm.rotation_euler = (0.0, 0.0, 0.0)
    left_leg.location = (0.5, 0.0, 2.0)
    left_leg.rotation_euler = (0.0, 0.0, 0.0)
    right_leg.location = (-0.5, 0.0, 2.0)
    right_leg.rotation_euler = (0.0, 0.0, 0.0)

# Clear existing animation data
for obj in animated_objs:
    if obj.animation_data:
        obj.animation_data_clear()

# --- 1. ANIMATION: Baller_Idle (48 frames) ---
reset_to_tpose()
# Keyframe Idle
for frame, torso_z, arm_sway in [(0, 3.0, 0.0), (24, 3.03, 0.035), (48, 3.0, 0.0)]:
    bpy.context.scene.frame_set(frame)
    # Torso
    torso.location = (0.0, 0.0, torso_z)
    torso.rotation_euler = (0.0, 0.0, 0.0)
    torso.keyframe_insert(data_path="location", frame=frame)
    torso.keyframe_insert(data_path="rotation_euler", frame=frame)
    # Arms down at sides
    left_arm.rotation_euler = (0.0, math.radians(85) - arm_sway, 0.0)
    left_arm.keyframe_insert(data_path="rotation_euler", frame=frame)
    right_arm.rotation_euler = (0.0, math.radians(-85) + arm_sway, 0.0)
    right_arm.keyframe_insert(data_path="rotation_euler", frame=frame)
    # Legs still
    left_leg.rotation_euler = (0.0, 0.0, 0.0)
    left_leg.keyframe_insert(data_path="rotation_euler", frame=frame)
    right_leg.rotation_euler = (0.0, 0.0, 0.0)
    right_leg.keyframe_insert(data_path="rotation_euler", frame=frame)
    # Head still
    head.rotation_euler = (0.0, 0.0, 0.0)
    head.keyframe_insert(data_path="rotation_euler", frame=frame)

# Push Idle actions to NLA tracks
for obj in animated_objs:
    if obj.animation_data and obj.animation_data.action:
        act = obj.animation_data.action
        act.name = f"{obj.name}_Idle"
        track = obj.animation_data.nla_tracks.new()
        track.name = "Baller_Idle"
        strip = track.strips.new("Baller_Idle", 0, act)
        obj.animation_data.action = None

print("Baked Baller_Idle to NLA tracks!")

# --- 2. ANIMATION: Baller_Walk (24 frames) ---
reset_to_tpose()
walk_keys = [
    # (frame, leg_angle, torso_z)
    (0,  math.radians(30), 3.0),
    (6,  math.radians(0),  3.08),
    (12, math.radians(-30), 3.0),
    (18, math.radians(0),  3.08),
    (24, math.radians(30), 3.0),
]

for frame, leg_ang, torso_z in walk_keys:
    bpy.context.scene.frame_set(frame)
    # Torso
    torso.location = (0.0, 0.0, torso_z)
    torso.rotation_euler = (0.0, 0.0, 0.0)
    torso.keyframe_insert(data_path="location", frame=frame)
    torso.keyframe_insert(data_path="rotation_euler", frame=frame)
    # Legs (alternating pendulum)
    left_leg.rotation_euler = (leg_ang, 0.0, 0.0)
    left_leg.keyframe_insert(data_path="rotation_euler", frame=frame)
    right_leg.rotation_euler = (-leg_ang, 0.0, 0.0)
    right_leg.keyframe_insert(data_path="rotation_euler", frame=frame)
    # Arms (counter-swinging with arms down at sides)
    left_arm.rotation_euler = (-leg_ang, math.radians(85), 0.0)
    left_arm.keyframe_insert(data_path="rotation_euler", frame=frame)
    right_arm.rotation_euler = (leg_ang, math.radians(-85), 0.0)
    right_arm.keyframe_insert(data_path="rotation_euler", frame=frame)
    # Head slight bob
    head.rotation_euler = (0.0, 0.0, 0.0)
    head.keyframe_insert(data_path="rotation_euler", frame=frame)

# Push Walk actions to NLA tracks
for obj in animated_objs:
    if obj.animation_data and obj.animation_data.action:
        act = obj.animation_data.action
        act.name = f"{obj.name}_Walk"
        track = obj.animation_data.nla_tracks.new()
        track.name = "Baller_Walk"
        strip = track.strips.new("Baller_Walk", 0, act)
        obj.animation_data.action = None

print("Baked Baller_Walk to NLA tracks!")

# --- 3. ANIMATION: Baller_Throw (40 frames) ---
reset_to_tpose()
# Frame 0: Rest
for frame in [0]:
    bpy.context.scene.frame_set(frame)
    torso.location = (0.0, 0.0, 3.0)
    torso.rotation_euler = (0.0, 0.0, 0.0)
    torso.keyframe_insert(data_path="location", frame=frame)
    torso.keyframe_insert(data_path="rotation_euler", frame=frame)
    left_arm.rotation_euler = (0.0, math.radians(85), 0.0)
    left_arm.keyframe_insert(data_path="rotation_euler", frame=frame)
    right_arm.rotation_euler = (0.0, math.radians(-85), 0.0)
    right_arm.keyframe_insert(data_path="rotation_euler", frame=frame)
    head.rotation_euler = (0.0, 0.0, 0.0)
    head.keyframe_insert(data_path="rotation_euler", frame=frame)
    left_leg.rotation_euler = (0.0, 0.0, 0.0)
    left_leg.keyframe_insert(data_path="rotation_euler", frame=frame)
    right_leg.rotation_euler = (0.0, 0.0, 0.0)
    right_leg.keyframe_insert(data_path="rotation_euler", frame=frame)

# Frame 14: Iconic Menacing Windup
bpy.context.scene.frame_set(14)
torso.rotation_euler = (0.0, 0.0, math.radians(25))
torso.keyframe_insert(data_path="rotation_euler", frame=14)
head.rotation_euler = (0.0, 0.0, math.radians(-25)) # Eyes locked on target
head.keyframe_insert(data_path="rotation_euler", frame=14)
left_arm.rotation_euler = (math.radians(-80), math.radians(20), 0.0) # Pointing left arm forward
left_arm.keyframe_insert(data_path="rotation_euler", frame=14)
right_arm.rotation_euler = (math.radians(95), math.radians(-40), math.radians(30)) # Winding ball back high
right_arm.keyframe_insert(data_path="rotation_euler", frame=14)

# Frame 18: Tension Hold
bpy.context.scene.frame_set(18)
torso.rotation_euler = (0.0, 0.0, math.radians(28))
torso.keyframe_insert(data_path="rotation_euler", frame=18)
head.rotation_euler = (0.0, 0.0, math.radians(-28))
head.keyframe_insert(data_path="rotation_euler", frame=18)
left_arm.rotation_euler = (math.radians(-80), math.radians(20), 0.0)
left_arm.keyframe_insert(data_path="rotation_euler", frame=18)
right_arm.rotation_euler = (math.radians(100), math.radians(-40), math.radians(32))
right_arm.keyframe_insert(data_path="rotation_euler", frame=18)

# Frame 24: Forward Snap Throw Release!
bpy.context.scene.frame_set(24)
torso.rotation_euler = (0.0, 0.0, math.radians(-25))
torso.keyframe_insert(data_path="rotation_euler", frame=24)
head.rotation_euler = (0.0, 0.0, math.radians(15))
head.keyframe_insert(data_path="rotation_euler", frame=24)
left_arm.rotation_euler = (math.radians(30), math.radians(85), 0.0)
left_arm.keyframe_insert(data_path="rotation_euler", frame=24)
right_arm.rotation_euler = (math.radians(-65), math.radians(-80), 0.0) # Whipped forward!
right_arm.keyframe_insert(data_path="rotation_euler", frame=24)

# Frame 40: Recovery back to Idle rest
bpy.context.scene.frame_set(40)
torso.rotation_euler = (0.0, 0.0, 0.0)
torso.keyframe_insert(data_path="rotation_euler", frame=40)
head.rotation_euler = (0.0, 0.0, 0.0)
head.keyframe_insert(data_path="rotation_euler", frame=40)
left_arm.rotation_euler = (0.0, math.radians(85), 0.0)
left_arm.keyframe_insert(data_path="rotation_euler", frame=40)
right_arm.rotation_euler = (0.0, math.radians(-85), 0.0)
right_arm.keyframe_insert(data_path="rotation_euler", frame=40)

# Push Throw actions to NLA tracks
for obj in animated_objs:
    if obj.animation_data and obj.animation_data.action:
        act = obj.animation_data.action
        act.name = f"{obj.name}_Throw"
        track = obj.animation_data.nla_tracks.new()
        track.name = "Baller_Throw"
        strip = track.strips.new("Baller_Throw", 0, act)
        obj.animation_data.action = None

print("Baked Baller_Throw to NLA tracks!")

# Reset to T-pose for default view
reset_to_tpose()
bpy.context.scene.frame_set(0)

# Also test GLB export to verify clean export
glb_path = r"C:\dev stuff\projects\game_dev\baller.glb"
bpy.ops.export_scene.gltf(
    filepath=glb_path,
    export_format='GLB',
    use_selection=False,
    export_nla_strips=True,
    export_def_bones=True,
    export_apply=False
)
print("Exported baller.glb with animations successfully!")

# Save blend files
bpy.ops.wm.save_mainfile(filepath=r"C:\Users\veerg\blender files\baller.blend")
shutil.copy2(r"C:\Users\veerg\blender files\baller.blend", r"C:\dev stuff\projects\game_dev\baller.blend")
print("Saved both baller.blend files!")

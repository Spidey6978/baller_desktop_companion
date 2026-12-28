import bpy
import mathutils
import math
import shutil

print("=== CREATING CANONICAL R6 ARMATURE ===")

# Remove any old armature if exists
old_arm = bpy.data.objects.get("Baller_Armature") or bpy.data.objects.get("Armature")
if old_arm:
    bpy.data.objects.remove(old_arm, do_unlink=True)

# 1. Create Armature Data and Object
arm_data = bpy.data.armatures.new("Baller_Armature_Data")
arm_data.display_type = 'OCTAHEDRAL'
arm_obj = bpy.data.objects.new("Baller_Armature", arm_data)
arm_obj.show_in_front = True
bpy.context.collection.objects.link(arm_obj)
arm_obj.location = (0.0, 0.0, 0.0)
arm_obj.rotation_euler = (0.0, 0.0, 0.0)

# 2. Enter Edit Mode to create bones
bpy.context.view_layer.objects.active = arm_obj
bpy.ops.object.mode_set(mode='EDIT')
eb = arm_data.edit_bones

# Torso (Z from 2.0 to 4.0)
b_torso = eb.new("Torso")
b_torso.head = (0.0, 0.0, 2.0)
b_torso.tail = (0.0, 0.0, 4.0)

# Head (Z from 4.0 to 5.2)
b_head = eb.new("Head")
b_head.head = (0.0, 0.0, 4.0)
b_head.tail = (0.0, 0.0, 5.2)
b_head.parent = b_torso

# Left Arm (Shoulder at 1.0, 0, 4.0; Hand at 3.0, 0, 4.0)
b_l_arm = eb.new("Left_Arm")
b_l_arm.head = (1.0, 0.0, 4.0)
b_l_arm.tail = (3.0, 0.0, 4.0)
b_l_arm.parent = b_torso

# Right Arm (Shoulder at -1.0, 0, 4.0; Hand at -3.0, 0, 4.0)
b_r_arm = eb.new("Right_Arm")
b_r_arm.head = (-1.0, 0.0, 4.0)
b_r_arm.tail = (-3.0, 0.0, 4.0)
b_r_arm.parent = b_torso

# Left Leg (Hip at 0.5, 0, 2.0; Foot at 0.5, 0, 0.0)
b_l_leg = eb.new("Left_Leg")
b_l_leg.head = (0.5, 0.0, 2.0)
b_l_leg.tail = (0.5, 0.0, 0.0)
b_l_leg.parent = b_torso

# Right Leg (Hip at -0.5, 0, 2.0; Foot at -0.5, 0, 0.0)
b_r_leg = eb.new("Right_Leg")
b_r_leg.head = (-0.5, 0.0, 2.0)
b_r_leg.tail = (-0.5, 0.0, 0.0)
b_r_leg.parent = b_torso

# Dodgeball (Right Hand at -3.0, 0, 4.0)
b_ball = eb.new("Dodgeball")
b_ball.head = (-3.0, 0.0, 4.0)
b_ball.tail = (-3.0, 0.0, 5.0)
b_ball.parent = b_r_arm

bpy.ops.object.mode_set(mode='OBJECT')
print("Created all bones at exact joint sockets!")

# 3. Parent meshes to bones
# Mapping of Mesh Object -> Bone Name
bone_mapping = {
    "Torso": "Torso",
    "Head": "Head",
    "Left_Arm": "Left_Arm",
    "Right_Arm": "Right_Arm",
    "Left_Leg": "Left_Leg",
    "Right_Leg": "Right_Leg",
    "Dodgeball": "Dodgeball",
}

for mesh_name, bone_name in bone_mapping.items():
    obj = bpy.data.objects.get(mesh_name)
    if not obj:
        continue
    # Clear old parent
    obj.parent = None
    # Set parent to armature bone
    obj.parent = arm_obj
    obj.parent_type = 'BONE'
    obj.parent_bone = bone_name
    
    # Compute inverse matrix so world position doesn't shift
    # The bone's world matrix in rest pose:
    bone = arm_obj.data.bones[bone_name]
    bone_matrix_world = arm_obj.matrix_world @ bone.matrix_local
    obj.matrix_parent_inverse = bone_matrix_world.inverted()
    print(f"Parented {mesh_name} to bone {bone_name}")

# Face_Decal parented to Head mesh (or Head bone)
face_decal = bpy.data.objects.get("Face_Decal")
head_obj = bpy.data.objects.get("Head")
if face_decal and head_obj:
    face_decal.parent = head_obj
    face_decal.matrix_parent_inverse = head_obj.matrix_world.inverted()
    print("Face_Decal parented to Head mesh!")

# 4. Test rotating Left_Arm and Right_Arm in Pose Mode
bpy.context.view_layer.objects.active = arm_obj
bpy.ops.object.mode_set(mode='POSE')
pb = arm_obj.pose.bones

# Test pose: Left arm swinging, Right arm with ball raised
pb["Left_Arm"].rotation_mode = 'XYZ'
pb["Left_Arm"].rotation_euler = (math.radians(-30), 0.0, 0.0)

pb["Right_Arm"].rotation_mode = 'XYZ'
pb["Right_Arm"].rotation_euler = (math.radians(30), 0.0, 0.0)

pb["Left_Leg"].rotation_mode = 'XYZ'
pb["Left_Leg"].rotation_euler = (math.radians(30), 0.0, 0.0)

pb["Right_Leg"].rotation_mode = 'XYZ'
pb["Right_Leg"].rotation_euler = (math.radians(-30), 0.0, 0.0)

bpy.ops.object.mode_set(mode='OBJECT')

cam = bpy.data.objects.get("Cam")
cam.location = (3.5, -7.5, 3.2)
cam.rotation_euler = (math.radians(78), 0, math.radians(25))

bpy.context.scene.render.filepath = r"C:\dev stuff\projects\game_dev\verify_rig_pose.png"
bpy.ops.render.render(write_still=True)
print("Rendered verify_rig_pose.png")

# Reset pose to rest
bpy.ops.object.mode_set(mode='POSE')
for pbone in pb:
    pbone.rotation_euler = (0, 0, 0)
    pbone.location = (0, 0, 0)
bpy.ops.object.mode_set(mode='OBJECT')

bpy.ops.wm.save_mainfile(filepath=r"C:\Users\veerg\blender files\baller.blend")
shutil.copy2(r"C:\Users\veerg\blender files\baller.blend", r"C:\dev stuff\projects\game_dev\baller.blend")
print("Saved rig setup to baller.blend!")

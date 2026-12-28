import bpy
import mathutils
import math

# Let's inspect what building an exact R6 Armature on Baller looks like:
# Baller dimensions:
# Torso: X=[-1, 1], Y=[-0.5, 0.5], Z=[2, 4] -> Center (0, 0, 3)
# Head: X=[-0.6, 0.6], Y=[-0.6, 0.6], Z=[4, 5.2] -> Pivot (0, 0, 4)
# Left_Arm: X=[1, 3], Y=[-0.5, 0.5], Z=[3.5, 4.5] (in T-pose) -> Shoulder Pivot (1, 0, 4)
# Right_Arm: X=[-3, -1], Y=[-0.5, 0.5], Z=[3.5, 4.5] (in T-pose) -> Shoulder Pivot (-1, 0, 4)
# Left_Leg: X=[0, 1], Y=[-0.5, 0.5], Z=[0, 2] -> Hip Pivot (0.5, 0, 2)
# Right_Leg: X=[-1, 0], Y=[-0.5, 0.5], Z=[0, 2] -> Hip Pivot (-0.5, 0, 2)
# Dodgeball: Center (-3, 0, 4) -> at right hand

print("Joint pivots:")
print("Torso: (0, 0, 2) to (0, 0, 4)")
print("Head: (0, 0, 4) to (0, 0, 5.2)")
print("Left_Arm: (1, 0, 4) to (3, 0, 4)")
print("Right_Arm: (-1, 0, 4) to (-3, 0, 4)")
print("Left_Leg: (0.5, 0, 2) to (0.5, 0, 0)")
print("Right_Leg: (-0.5, 0, 2) to (-0.5, 0, 0)")

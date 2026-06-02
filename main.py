import numpy as np

from forward_kinematics import forward_kinematics
from inverse_kinematics import inverse_kinematics
from verify import verify_solution


q = np.radians([30, -45, 60, 20, 10, 15])

print("Original Joint Angles (degrees)")
print(np.degrees(q))

print("\nForward Kinematics")

T = forward_kinematics(q)

print(T)

target_pos = T[:3, 3]

print("\nTarget Position")
print(target_pos)

print("\nInverse Kinematics")

ik_q = inverse_kinematics(target_pos)

print(np.degrees(ik_q))

print("\nVerification")

fk_pos, error = verify_solution(ik_q, target_pos)

print("FK Position:")
print(fk_pos)

print("\nPosition Error:")
print(error)
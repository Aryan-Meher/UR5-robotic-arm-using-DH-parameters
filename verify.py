import numpy as np
from forward_kinematics import forward_kinematics

def verify_solution(q, target_pos):

    T = forward_kinematics(q)

    fk_pos = T[:3, 3]

    error = np.linalg.norm(target_pos - fk_pos)

    return fk_pos, error
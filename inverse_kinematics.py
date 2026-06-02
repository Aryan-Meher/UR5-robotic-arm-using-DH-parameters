import numpy as np
from scipy.optimize import minimize
from forward_kinematics import forward_kinematics

def objective(q, target_pos):

    T = forward_kinematics(q)

    current_pos = T[:3, 3]

    return np.linalg.norm(current_pos - target_pos)

def inverse_kinematics(target_pos):

    q0 = np.zeros(6)

    result = minimize(
        objective,
        q0,
        args=(target_pos,),
        method='BFGS'
    )

    return result.x
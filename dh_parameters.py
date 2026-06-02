import numpy as np

# UR5 DH Parameters

DH_TABLE = [
    [0, np.pi/2, 0.089159],
    [-0.425, 0, 0],
    [-0.39225, 0, 0],
    [0, np.pi/2, 0.10915],
    [0, -np.pi/2, 0.09465],
    [0, 0, 0.0823]
]

def dh_matrix(a, alpha, d, theta):

    return np.array([
        [np.cos(theta), -np.sin(theta)*np.cos(alpha),
         np.sin(theta)*np.sin(alpha), a*np.cos(theta)],

        [np.sin(theta), np.cos(theta)*np.cos(alpha),
         -np.cos(theta)*np.sin(alpha), a*np.sin(theta)],

        [0, np.sin(alpha), np.cos(alpha), d],

        [0, 0, 0, 1]
    ])
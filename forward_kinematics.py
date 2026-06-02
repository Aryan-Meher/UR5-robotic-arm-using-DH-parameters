import numpy as np
from dh_parameters import DH_TABLE, dh_matrix

def forward_kinematics(q):

    T = np.eye(4)

    for i in range(6):

        a = DH_TABLE[i][0]
        alpha = DH_TABLE[i][1]
        d = DH_TABLE[i][2]

        A = dh_matrix(a, alpha, d, q[i])

        T = T @ A

    return T
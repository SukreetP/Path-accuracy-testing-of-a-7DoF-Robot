import math

import numpy as np

from src import transformations as transform

def forwardKinematics (theta):
    t0_7 = transform.homogenousMatrix(theta)
    r0_7 = transform.tr2rot(t0_7)
    orientation = transform.rot2euler(r0_7)
    position = transform.pos(t0_7)

    print("Position : {} \n Orientation : {} \n".format(position, orientation*180/math.pi))

    return position,orientation
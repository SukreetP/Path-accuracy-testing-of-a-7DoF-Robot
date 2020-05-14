import math
from src import transformations as transform

def forwardKinematics (theta):
    t0_7 = transform.homogenousTMatrix(theta)
    r0_7 = transform.tr2rot(t0_7)
    print("Rotmat \n",r0_7)
    orientation = transform.rot2euler(r0_7)
    position = transform.pos(t0_7)
    print(orientation)
    print("Euler to Homogenous \n",transform.euler2rot(orientation))
    print("Position : {} \n Orientation : {} \n".format(position, orientation))

    return position,orientation

theta = [0, 0, 0, 0, math.pi/2, math.pi/4, math.pi/2]
forwardKinematics(theta)
import math
from src import transformations as transform

def forwardKinematics (theta):
    t0_7 = transform.homogenousTMatrix(theta)
    print(t0_7)
    r0_7 = transform.tr2rot(t0_7)
    print("Rotmat \n",r0_7)
    orientation = transform.rot2euler(r0_7)
    position = transform.pos(t0_7)
    print(orientation)
    print("Euler to Homogenous \n",transform.euler2rot(orientation))
    print("Position : {} \n Orientation : {} \n".format(position, orientation))

    return position,orientation

theta = [30*math.pi/180,-45*math.pi/180,60*math.pi/180,75*math.pi/180,-20*math.pi/180,95*math.pi/180,-80*math.pi/180]
forwardKinematics(theta)
import math
from src import transformations as transform


def precision(number, cutoff):
    return (int(number * (10 ** cutoff))) * (10 ** (-cutoff))


class DirectKinematics:
    #Creates constructor for class object
    def __init__(self, theta):
        self.theta = theta

    def forward_kinematics(self):
        # Converts
        t0_7 = transform.homogeneousTMatrix(self.theta)
        print(t0_7)
        r0_7 = transform.tr2rot(t0_7)
        print("Rotmat \n",r0_7)
        orientation = transform.rot2euler(r0_7)
        position = transform.pos(t0_7)
        print(orientation)
        print("Euler to Homogeneous \n",transform.euler2rot(orientation))
        print("Position : {} \n Orientation : {} \n".format(position, orientation))
        sixDPos = [precision(position[0],3),precision(position[1],3),precision(position[2],3),precision(orientation[0],4),precision(orientation[1],4),precision(orientation[2],4)]
        return sixDPos


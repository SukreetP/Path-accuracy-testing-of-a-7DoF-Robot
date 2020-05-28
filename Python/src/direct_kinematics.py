import math
from src import transformations as transform


class DirectKinematics:

    def __init__(self, theta):
        self.theta = theta

    def convert_degree_to_radians(self):
        print(self.theta)
        return [math.radians(i) for i in self.theta]

    def forward_kinematics(self):
        self.theta = DirectKinematics.convert_degree_to_radians(self)
        t0_7 = transform.homogenousTMatrix(self.theta)
        print(t0_7)
        r0_7 = transform.tr2rot(t0_7)
        print("Rotmat \n",r0_7)
        orientation = transform.rot2euler(r0_7)
        position = transform.pos(t0_7)
        print(orientation)
        print("Euler to Homogeneous \n",transform.euler2rot(orientation))
        print("Position : {} \n Orientation : {} \n".format(position, orientation))

        sixDPos = [position[0],position[1],position[2],orientation[0],orientation[1],orientation[2]]
        return sixDPos

#theta = [30*math.pi/180,-45*math.pi/180,60*math.pi/180,75*math.pi/180,-20*math.pi/180,95*math.pi/180,-80*math.pi/180]
#forwardKinematics(theta)


### check if this can be called from the main.


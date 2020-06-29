# -*- coding: utf-8 -*-
"""
Created on Fri May 15 18:11:39 2020

@author: Sukreet
"""

# TODO :Joint spaces
#  closeness to singularity,
#  closeness to limits.
#  "backlash - If moving in one direction and same at the other direction 0 to 90 or 0 -270"
#  List of many results generated using multiple arm angles and GC parameters!!!

# TODO : Cartesian spaces - separate the 3D space of the sensor in to quadrants. Test along x axis and y axis. Or

# TODO : FOV = finding the volume of the sensor can give us almost similar output.

# TODO : Velocity- change of velocities at joints.

# TODO : Smoothness of trajectories - LIN, PTP, SPLINE movement with jerks or smooth.

# TODO : Arm angle (Elbow position) Specify the configurations with same arm angle.
#  Test configuration => implementation of kuka sunrise
#  Spline - ref manual kuka control points.

import math
import unittest
import numpy as np
from src.transformations import homogeneousTMatrix
from src.transformations import tr2rot
from src.transformations import rot2euler
from src.transformations import pos

# from inverse_kinematics import global_coordinate
# from inverse_kinematics import jointAngles
# from inverse_kinematics import inverseKinematics


# Input joint angles
theta = [30 * math.pi / 180, -45 * math.pi / 180, 60 * math.pi / 180, 75 * math.pi / 180, -20 * math.pi / 180,
         95 * math.pi / 180, -80 * math.pi / 180]
# print(arr) #prints the value in radians
h = homogeneousTMatrix(theta)
print("Transformation_matrix \n", h)

r = tr2rot(h)
print("\n Rotational_matrix \n", r)

orientation = rot2euler(r)
position = pos(h)

print("\n position \n", position)
print("\n orientation \n", orientation)

s = np.concatenate((position, orientation))
print("\n Position_&_Orientation \n", s)

# GC values
# GC_values = (input("Enter GC values : "))
# x = 3
# a = [int(x) for x in GC_values.split()]
# print(a)

# input Psi vlaues
# Psi_value = float(input("Enter Psi value : "))
# print(Psi_value)

# inverseKinematics(-299.08957306,-542.70041488,678.83033423,0.02228755,-0.32473277,0.09474228, arr)
# print(inverseKinematics)

Resulting_matrix = np.array([[9.43500000e-01, -1.01700000e-01, -3.15400000e-01, -2.99089600e+02],
                             [8.97000000e-02, 9.94600000e-01, -5.24000000e-02, -5.42700400e+02],
                             [3.19100000e-01, 2.11000000e-02, 9.47500000e-01, 6.78830300e+02],
                             [0.00000000e+00, 0.00000000e+00, 0.00000000e+00, 1.00000000e+00]])


# Resulting_joint_angles = np.array([[-115.8158,107.2721, 0.,75. , -143.2641,25.8884, -90.9575]])

class Test_transformation_matrix(unittest.TestCase):

    def test_result_1(self):
        self.assertTrue((h == Resulting_matrix).all, "Should be the resulting transformation matrix")


 #class Test_inverse_kinematics(unittest.TestCase):

# def test_result_2(self):
# self.assertTrue(())


if __name__ == '__main__':
    unittest.main()
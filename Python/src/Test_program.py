# -*- coding: utf-8 -*-
"""
Created on Fri May 15 18:11:39 2020

@author: Sukreet
"""
import math
import unittest
import numpy as np
from transformations import homogenousTMatrix
#from inverse_kinematics import inverseKinematics

#Input joint angles
theta = np.array([30,-45,60,75,-20,95,-80])
arr = [float(int(x1)*(math.pi/180)) for x1 in theta]
#print(arr) #prints the value in radians
n = homogenousTMatrix(arr)


#GC values
#GC_values = (input("Enter GC values : "))
#x = 3
#a = [int(x) for x in GC_values.split()]
#print(a)

#input Psi vlaues
#Psi_value = float(input("Enter Psi value : "))
#print(Psi_value)

Resulting_matrix = np.array([[ 9.43485717e-01 -1.01655600e-01 -3.15437537e-01 -2.99089573e+02],
 [  8.96564010e-02,   9.94595417e-01,  -5.23611126e-02,         -5.42700415e+02],
 [  3.19055529e-01,   2.11209675e-02,   9.47500646e-01,          6.78830334e+02],
 [  0.00000000e+00,   0.00000000e+00,   0.00000000e+00,          1.00000000e+00]])

#Resulting_inverse_kinematics = np.array([[-115.8158,107.2721, 0.,75. , -143.2641,25.8884, -90.9575]])

class Test_transformation_matrix(unittest.TestCase):
    
    def test_result_1(self):
        self.assertTrue((n == Resulting_matrix).all,"Should be the resulting transformation matrix")
        


#class Test_inverse_kinematics(unittest.TestCase):
    
    #def test_result_2(self):
       # self.assertTrue(expr)
        
        
if __name__ == '__main__':
     unittest.main()
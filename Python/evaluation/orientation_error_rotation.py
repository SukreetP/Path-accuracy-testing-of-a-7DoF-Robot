import math
import numpy as np

def oreintation(R1,R2):
    '''R1 is robot rotation matrix and R2 is camera rotation matrix'''
    #Robot
    t1 = np.trace(R1)
    a1 = (t1-1)/2
    theta1 = math.acos(a1)
    
    # Camera 
    t2 = np.trace(R2)
    a2 = (t2-1)/2
    theta2 = math.acos(a2)
    
    # Distance measure 
    distance_measure = theta1-theta2
    print(distance_measure)
    return  distance_measure
	


# TEST EXAMPLE
# Rotation matrix for Robot
R1 = np.eye(3)
# Rotation matrix for Camera
R2= np.random.random((3, 3))
oreintation(R1,R2)


import math
import numpy as np
from numpy import linalg as LA

# Convert euler angles to quaternion

def euler_to_quaternion(roll, pitch, yaw):

        qx = np.sin(roll/2) * np.cos(pitch/2) * np.cos(yaw/2) - np.cos(roll/2) * np.sin(pitch/2) * np.sin(yaw/2)
        qy = np.cos(roll/2) * np.sin(pitch/2) * np.cos(yaw/2) + np.sin(roll/2) * np.cos(pitch/2) * np.sin(yaw/2)
        qz = np.cos(roll/2) * np.cos(pitch/2) * np.sin(yaw/2) - np.sin(roll/2) * np.sin(pitch/2) * np.cos(yaw/2)
        qw = np.cos(roll/2) * np.cos(pitch/2) * np.cos(yaw/2) + np.sin(roll/2) * np.sin(pitch/2) * np.sin(yaw/2)

        return np.array([qx, qy, qz, qw])
        
                  
     
# Example      
q1 = (euler_to_quaternion(1,1,1))
q2=  (euler_to_quaternion(1,1,1))  



# Calculate ||q1-q2||<d....Measure of similarity for  quaternion..Alternate is to use q1q2=1 ==> Similar orientation, here normal product of matrix is used

def distance(Q1,Q2):
  	 dist = LA.norm(Q1-Q2)    
   	 return dist


print("The value for measure of similarity for quaternions:",distance(q1,q2))

# -*- coding: utf-8 -*-

"""**Equation of sphere: (x - h)² + (y - k)² + (z - l)² = r², where (h, k, l) represents the center of the sphere, r represents the radius, and x, y, and z are the coordinates of the points on the surface of the sphere.**

#     PROGRAM FOR CONTAINMENT OF POINT IN A SPHERE
# Input: 1. Center coordinate: h,k,l
     #     2. Radius of sphere: r
       #   3. offset of different axis eg. a for z-axis. This helps to exclude platform
       #   output: x,y,z value if it lies insdie or on sphere
       #      Test: Pass random but sensibe value of x,y and z to be checked by the function center_point_distance(h,k,l,x,y,z) """
              
import math 

# function to calculate distance between center and given point of sphere
r = 5 # radius of sphere 
a = 1.5  # a is the distance so as to exclude platform (makes radius shorter by 'a' distance)

def center_point_distance(h, k, l, x, y, z, ): 
    # if (x < r) and (y<r) and (z<r-a):
    # a is point such that it excludes the platform
      
      x1 = math.pow((x-h), 2) 
      y1 = math.pow((y-k), 2) 
      z1 = math.pow((z-l), 2) 
      return (x1 + y1 + z1) # distance between the centre and a given point 

#Test for the containment of point in the sphere     
  
# distance between centre and point is less than radius 
if result<(r**2) and (x<r) and (y<r) and (z<r-a): 
    print("Point lies inside the sphere:",x,y,z)  
  
# distance between centre and point is equal to radius 
elif result ==(r**2) and (x<=r) and (y<=r) and (z<r-a): 
    print("Point lies on the sphere",x,y,z)  
  
# distance between centre and point is greater than radius 
else: 
    print("Point lies outside the sphere")  


# test   values
#h,k,l are coordinate of center, these all can be taken as zero for center at origin
h = 1;k = 2 ;l = 3

# coordinates of the given point to be tested
x = 1;y = 2 ;z = 3


# function call to calculate distance between centre and given point 
result = center_point_distance(h, k, l, x, y, z);

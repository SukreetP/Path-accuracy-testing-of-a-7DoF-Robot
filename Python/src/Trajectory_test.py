# -*- coding: utf-8 -*-
"""
Created on Fri Jun  5 21:17:32 2020

@author: Sukreet
"""

import numpy as np
import random
from scipy.spatial import distance


cartesian_points =200 * np.random.random((50,3)) - 100

print("\n x y z coordinates \n", cartesian_points)

generated_points = cartesian_points


#print("\n eucledian_distance \n", dist )
def Configuration_set(starting_position,end_position,dist):
    starting_position = random.choice(generated_points)
    print("\n starting position \n", starting_position)
    end_position = random.choice(generated_points)
    print("\n end position \n", end_position)
    dist = distance.euclidean(starting_position, end_position)
    if dist > 200:
        print("\n new configuration needed \n")
    else:
        print("\n eucledian_distance \n", dist )
        
x = random.choice(generated_points)
y = random.choice(generated_points)
d = distance.euclidean(x, y)

Configuration_set(x,y,d)


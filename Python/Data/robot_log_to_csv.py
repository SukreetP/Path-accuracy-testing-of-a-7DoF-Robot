# -*- coding: utf-8 -*-
"""
Created on Tue Apr 27 20:59:43 2021

@author: Sukreet
"""
import csv
import numpy as np

from src.kinematics.direct_kinematics import DirectKinematics
import src.transformations as transform
from src.kinematics import direct_kinematics
import itertools
from datetime import datetime


def logtocsv(path):
    SixDpos = []
    time_list = []
    time_list2 = []
    arm_angles = []
    results = []
    time_list3 = []
    x = []

    log_data = open(path + '.log', 'r')
    for line in log_data:
        confs = line.split()
        time_in_sec = confs[0][:]
        time_in_nano_sec = confs[1][:]
        A1 = confs[2][:]
        A2 = confs[3][:]
        A3 = confs[4][:]
        A4 = confs[5][:]
        A5 = confs[6][:]
        A6 = confs[7][:]
        A7 = confs[8][:]
        arm_angles.append([A1, A2, A3, A4, A5, A6, A7])
        arm_angles[0].clear()
        arm_angles = [[float(j) for j in i] for i in arm_angles]
        time_list.append([time_in_sec])
        time_list[0].clear()

    time_list2 = [[float(j) for j in i] for i in time_list]

    for i in arm_angles:
        s = DirectKinematics(transform.convert_degree_to_radians(i))
        y = s.forward_kinematics()
        SixDpos.append(y)

    for i in range(len(SixDpos)):
        results.append(time_list2[i] + SixDpos[i])

    with open(path + '.csv', 'w', newline='') as csvfile:
        print("Created a file and writing the data")
        config_writer = csv.writer(csvfile, delimiter=',',
                                   quotechar='|', quoting=csv.QUOTE_MINIMAL)
        config_writer.writerows([["Time_in_sec", "X", "Y", "Z", "Alpha", "Beta", "Gamma"]])
        config_writer.writerows(results[1:])
    print("Finished writing")


filepath = '/mnt/c/Users/Metallica/Documents/robotic_path_testing_project/Python/Data/experiment_2_07_2021' \
           '/experiment_2_07_2021/arm_angle_robot/'
filepath = '/mnt/c/Users/Metallica/Downloads/23_July/robot log/Recording_sensor_registration_'

for i in range(1, 3):
    logtocsv((filepath + str(i)))

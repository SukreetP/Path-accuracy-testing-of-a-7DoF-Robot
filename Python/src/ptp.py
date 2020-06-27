import numpy as np
import math 

##acceleration_time  and step_time in second
acc_time=np.double(0.01)
step_time=np.double(0.001)

##velocity profile in degree per second (need to change for KUKA)
max_vel_profile = [105, 101, 107, 292, 258, 284] 

def computeThetaPTPSync(t, start, end, vel, speed_plateau, tc, t_duration_max):
    max_acc = np.double(vel/tc)
    theta_middle = np.double((abs(end-start))/2)
    
    if start<end:
        ##check for speed plateau : case1 and case2
        if speed_plateau:
            time_middle = np.double (math.sqrt((2 * theta_middle) / max_acc))
            total_time = np.double(t_duration_max)         
            if t <= time_middle:
                return (start + (0.5 * (max_acc) * (pow(t, 2))))
            elif t > time_middle:
                return (start + (max_acc * (pow(time_middle, 2))) - 0.5 * max_acc * (pow((t - total_time), 2)))

        else:
            total_time = math.double(t_duration_max)
            if t <= tc:
                return (start + (0.5 * max_acc * (pow(t, 2))))
            elif (tc < t) and (t <= (total_time - tc)):
                return (start + ((0.5 * max_acc * (pow(tc, 2))) + ((t - tc) * vel)))
            elif (total_time - tc) < t:
                return (start + ((max_acc * (pow(tc, 2))) + ((total_time - (2 * tc)) * vel) - (0.5 * max_acc * (pow((t - total_time), 2)))))
            
    elif (start > end):
        ##check for speed plateau : case1 and case2
        if speed_plateau:
            time_middle = np.double(math.sqrt((2 * theta_middle) / max_acc))
            total_time = np.double(t_duration_max)
            if t <= time_middle:
                return (start - (0.5 * (max_acc) * (pow(t, 2))))
            elif t > time_middle:
                return (start - ((max_acc * (pow(time_middle, 2))) + 0.5 * max_acc * (pow((t - total_time), 2))))
        else:
            total_time = math.double(t_duration_max)
            if t <= tc:
                return (start - (0.5 * max_acc * (pow(t, 2))))
            elif (tc < t) and (t <= (total_time - tc)):
                return (start - ((0.5 * max_acc * (pow(tc, 2))) + ((t - tc) * vel)))
            elif (total_time - tc) < t :
                return (start - ((max_acc * (pow(tc, 2))) + ((total_time - (2 * tc)) * vel) - (0.5 * max_acc * (pow((t - total_time), 2)))))        
    

def check_speed_plateau_sync(start, end, max_vel, t_c):
    max_acc = np.double(max_vel / t_c)
    theta_middle = np.double((abs(end-start))/2)
    if (((max_acc*(pow(acc_time,2)))/2)) >= (theta_middle):
        return (True)
    elif ((max_acc*(pow(acc_time,2)))/2) < theta_middle:
        return(False)
    

def check_speed_plateau(start, end, max_vel):
    max_acc = np.double(max_vel / acc_time)
    theta_middle = np.double((abs(end-start))/2)
    if (((max_acc*(pow(acc_time,2)))/2)) >= theta_middle:
        return (True)
    elif (((max_acc*(pow(acc_time,2)))/2)) < (theta_middle) :
        return(False)

def computeTheta(t, start, end, max_vel, speed_plateau): 
    max_acc = np.double(max_vel / acc_time);
    theta_middle = np.double((abs(end - start)) / 2)

    if start < end: 
    ##check for speed plateau : case1 and case2
        if speed_plateau:
            time_middle = np.double(math.sqrt((2 * theta_middle) / max_acc))
            total_time = np.double(2 * time_middle)
            if t <= time_middle:
                return (start + (0.5 * (max_acc) * (pow(t, 2))))
            elif (t > time_middle):
                return (start + (max_acc * (pow(time_middle, 2))) - 0.5 * max_acc * (pow((t - total_time), 2)))
        else:
            total_time = np.double((2 * acc_time) + ((abs((end - start)) - (2 * ((max_acc) * pow(acc_time, 2) / 2))) / max_vel))
            if t <= acc_time:
                return (start + (0.5 * max_acc * (pow(t, 2))))
            elif (acc_time < t) and (t <= (total_time - acc_time)):
                return (start + ((0.5 * max_acc * (pow(acc_time, 2))) + ((t - acc_time) * max_vel)))
            elif (total_time - acc_time) < t :
                return (start + ((max_acc * (pow(acc_time, 2))) + ((total_time - (2 * acc_time)) * max_vel) - (0.5 * max_acc * (pow((t - total_time), 2)))))
    
    elif start > end:
        ##check for speed plateau : case1 and case2
        if speed_plateau:
            time_middle = np.double(math.sqrt((2 * theta_middle) / max_acc))
            total_time = np.double(2 * time_middle)
            if t <= time_middle:
                return (start - (0.5 * (max_acc) * (pow(t, 2))))
            elif t > time_middle:
                return (start - ((max_acc * (pow(time_middle, 2))) + 0.5 * max_acc * (pow((t - total_time), 2))))
        else:
            total_time = np.double((2 * acc_time) + ((abs((end - start)) - (2 * ((max_acc) * pow(acc_time, 2) / 2))) / max_vel))
            if t <= acc_time :
                return (start - (0.5 * max_acc * (pow(t, 2))))
            elif ((acc_time < t) and (t <= (total_time - acc_time))):
                return (start - ((0.5 * max_acc * (pow(acc_time, 2))) + ((t - acc_time) * max_vel)))
            elif (total_time - acc_time) < t:
                return (start - ((max_acc * (pow(acc_time, 2))) + ((total_time - (2 * acc_time)) * max_vel) - (0.5 * max_acc * (pow((t - total_time), 2)))))


## need to convert class/objects from the c++ code
def get_ptp_trajectory(start_cfg, end_cfg):
    
    NUM_JOINTS = 7 #this variable is undeclared in the c++ code, so need to confirm if we can declare it 
    #start = start_cfg[0, 45, 0, 65, -180, 45, 0]
    #end = end_cfg [150, 250, 65, 0, -30, 250, 0]
    max_acc = theta_middle = None
    total_time = []
    t = t_duration_max = t_no = t_count_max = 0
    
    test = [True] * NUM_JOINTS
    t_count = [0] * NUM_JOINTS


    for i in range(NUM_JOINTS):
        max_acc = (max_vel_profile[i] / acc_time)
        theta_middle = abs((end_cfg[i] - start_cfg[i]))/2
        test[i] = check_speed_plateau(start_cfg[i], end_cfg[i], max_vel_profile[i])
        
        if (test[i]):
            time_middle = np.double(math.sqrt((2 * theta_middle) / max_acc))
            total_time[i] = (2 * time_middle)
        else:
            total_time[i] = (2 * acc_time) + ((abs((end_cfg[i] - start_cfg[i])) - (2 * ((max_acc) * pow(acc_time, 2) / 2))) / max_vel_profile[i])

    for i in range(NUM_JOINTS):
        t_count[i] = math.ceil(total_time[i] / step_time)
        if (t_count_max < (t_count[i])):
            t_count_max = (t_count[i])

    theta = [[0]*1000]*NUM_JOINTS  #do we convert to double type? 
    sync = [True]
    
    if(sync!=True): #this condition will never be satisfied due to line140, so need to confirm
        ##synchronous PTP
        for j in range(NUM_JOINTS):
            t = 0;
            for t_no in t_count[j]: #need to confirm this (cpp: for (t_no = 0; t_no != t_count[j]; t_no++) {
                theta[t_no][j] = computeTheta(t, start_cfg[j], end_cfg[j], max_vel_profile[j], test[j]);
                t = t + step_time;
            
            for i in range(t_count[j], t_count_max+1):
                theta[i][j] = theta[i - 2][j];
    else:
        ##Synchronous PTP
        joint_no = 0
        new_limit_acc = [0] * NUM_JOINTS
        new_limit_vel = [0] * NUM_JOINTS
        
        for i in range(NUM_JOINTS):
            if (t_duration_max < (total_time[i])):
                t_duration_max = (total_time[i])
            
        
        for i in range(NUM_JOINTS): #the c++ code says ++i as increment, confirm for python
            max_acc = (max_vel_profile[i] / acc_time)
            t_c = np.double((0.5*(t_duration_max))- 0.5* math.sqrt(((((pow(t_duration_max,2))*max_acc)-(4*(end_cfg[i]-start_cfg[i])))/max_acc)))
            new_limit_vel[i] = ((abs(start_cfg[i]-end_cfg[i]))-(t_c*t_c*max_acc))/(t_duration_max-(2*t_c))
            t=0
            test[i] = check_speed_plateau_sync(start_cfg[i], end_cfg[i], new_limit_vel[i], t_c)
            
            for t_no in range(0, math.ceil(t_duration_max/step_time)+1): 
                theta[t_no][i] = computeThetaPTPSync(t, start_cfg[i], end_cfg[i], new_limit_vel[i], test[i], t_c, t_duration_max)
                t = t + step_time

    
    for i in range(t_count_max):       
        solutions = [theta[i][0], theta[i][1], theta[i][2], theta[i][3], theta[i][4], theta[i][5], theta[i][6]]       
        return solutions
            
 ##### THE PTP with CHANGES

import numpy as np
import math
from decimal import Decimal

##acceleration_time  and step_time in second
acc_time = 0.01
step_time = 0.001

##velocity profile in degree per second (changed for KUKA iiwa7 LBR R800)
max_vel_profile = [98.0, 98.0, 100.0, 130.0, 140.0, 180.0, 180.0]


def computeThetaPTPSync(t, start, end, vel, speed_plateau, tc, t_duration_max):
    max_acc = np.double(vel / tc)
    theta_middle = np.double((abs(end - start)) / 2)

    if start < end:
        ##check for speed plateau : case1 and case2
        if speed_plateau:
            time_middle = np.double(math.sqrt((2 * theta_middle) / max_acc))
            total_time = np.double(t_duration_max)
            if t <= time_middle:
                return (start + (0.5 * (max_acc) * (pow(t, 2))))
            elif t > time_middle:
                return (start + (max_acc * (pow(time_middle, 2))) - 0.5 * max_acc * (pow((t - total_time), 2)))

        else:
            total_time = math.double(t_duration_max)
            if t <= tc:
                return (start + (0.5 * max_acc * (pow(t, 2))))
            elif (tc < t) and (t <= (total_time - tc)):
                return (start + ((0.5 * max_acc * (pow(tc, 2))) + ((t - tc) * vel)))
            elif (total_time - tc) < t:
                return (start + ((max_acc * (pow(tc, 2))) + ((total_time - (2 * tc)) * vel) - (
                            0.5 * max_acc * (pow((t - total_time), 2)))))

    elif (start > end):
        ##check for speed plateau : case1 and case2
        if speed_plateau:
            time_middle = np.double(math.sqrt((2 * theta_middle) / max_acc))
            total_time = np.double(t_duration_max)
            if t <= time_middle:
                return (start - (0.5 * (max_acc) * (pow(t, 2))))
            elif t > time_middle:
                return (start - ((max_acc * (pow(time_middle, 2))) + 0.5 * max_acc * (pow((t - total_time), 2))))
        else:
            total_time = math.double(t_duration_max)
            if t <= tc:
                return (start - (0.5 * max_acc * (pow(t, 2))))
            elif (tc < t) and (t <= (total_time - tc)):
                return (start - ((0.5 * max_acc * (pow(tc, 2))) + ((t - tc) * vel)))
            elif (total_time - tc) < t:
                return (start - ((max_acc * (pow(tc, 2))) + ((total_time - (2 * tc)) * vel) - (
                            0.5 * max_acc * (pow((t - total_time), 2)))))


def check_speed_plateau_sync(start, end, max_vel, t_c):
    max_acc = np.double(max_vel / t_c)
    theta_middle = np.double((abs(end - start)) / 2)
    if (((max_acc * (pow(acc_time, 2))) / 2)) >= (theta_middle):
        return (True)
    elif ((max_acc * (pow(acc_time, 2))) / 2) < theta_middle:
        return (False)


def check_speed_plateau(start, end, max_vel):
    max_acc = np.double(max_vel / acc_time)
    theta_middle = np.double((abs(end - start)) / 2)
    if (((max_acc * (pow(acc_time, 2))) / 2)) >= theta_middle:
        return (True)
    elif (((max_acc * (pow(acc_time, 2))) / 2)) < (theta_middle):
        return (False)


def computeTheta(t, start, end, max_vel, speed_plateau):
    # max_acc = double(max_vel / acc_time)
    max_acc = (max_vel / acc_time)
    theta_middle = np.double((abs(end - start)) / 2)

    if start < end:
        ##check for speed plateau : case1 and case2
        if speed_plateau:
            time_middle = np.double(math.sqrt((2 * theta_middle) / max_acc))
            total_time = np.double(2 * time_middle)
            if t <= time_middle:
                return (start + (0.5 * (max_acc) * (pow(t, 2))))
            elif (t > time_middle):
                return (start + (max_acc * (pow(time_middle, 2))) - 0.5 * max_acc * (pow((t - total_time), 2)))
        else:
            total_time = np.double(
                (2 * acc_time) + ((abs((end - start)) - (2 * ((max_acc) * pow(acc_time, 2) / 2))) / max_vel))
            if t <= acc_time:
                return (start + (0.5 * max_acc * (pow(t, 2))))
            elif (acc_time < t) and (t <= (total_time - acc_time)):
                return (start + ((0.5 * max_acc * (pow(acc_time, 2))) + ((t - acc_time) * max_vel)))
            elif (total_time - acc_time) < t:
                return (start + ((max_acc * (pow(acc_time, 2))) + ((total_time - (2 * acc_time)) * max_vel) - (
                            0.5 * max_acc * (pow((t - total_time), 2)))))

    elif start > end:
        ##check for speed plateau : case1 and case2
        if speed_plateau:
            time_middle = np.double(math.sqrt((2 * theta_middle) / max_acc))
            total_time = np.double(2 * time_middle)
            if t <= time_middle:
                return (start - (0.5 * (max_acc) * (pow(t, 2))))
            elif t > time_middle:
                return (start - ((max_acc * (pow(time_middle, 2))) + 0.5 * max_acc * (pow((t - total_time), 2))))
        else:
            total_time = np.double(
                (2 * acc_time) + ((abs((end - start)) - (2 * ((max_acc) * pow(acc_time, 2) / 2))) / max_vel))
            if t <= acc_time:
                return (start - (0.5 * max_acc * (pow(t, 2))))
            elif ((acc_time < t) and (t <= (total_time - acc_time))):
                return (start - ((0.5 * max_acc * (pow(acc_time, 2))) + ((t - acc_time) * max_vel)))
            elif (total_time - acc_time) < t:
                return (start - ((max_acc * (pow(acc_time, 2))) + ((total_time - (2 * acc_time)) * max_vel) - (
                            0.5 * max_acc * (pow((t - total_time), 2)))))


## need to convert class/objects from the c++ code
def get_ptp_trajectory(start_cfg, end_cfg):
    acc_time_square = float(acc_time * acc_time)
    NUM_JOINTS = 7

    max_acc = theta_middle = None
    total_time = []
    t = t_duration_max = t_no = t_count_max = 0

    test = [True] * NUM_JOINTS
    t_count = [0] * NUM_JOINTS
    # max_acc = [0] * NUM_JOINTS
    total_time = [0] * NUM_JOINTS

    for i in range(0, NUM_JOINTS):
        max_acc = (max_vel_profile[i] / acc_time)
        print("Maximum Accuracy", max_acc)
        theta_middle = abs((end_cfg[i] - start_cfg[i])) / 2
        print("Theta Middle", theta_middle)
        print("Test Actual", test)
        test[i] = check_speed_plateau(start_cfg[i], end_cfg[i], max_vel_profile[i])
        print("Test", test)
        if (test[i]):
            time_middle = (math.sqrt((2 * theta_middle) / max_acc))
            print("Time Middle", time_middle)
            total_time[i] = (2 * time_middle)
            print("Total Time", total_time)
        else:
            print("Accuracy Time", acc_time)
            print(type(acc_time))
            total_time[i] = (2 * acc_time) + (
                        (abs((end_cfg[i] - start_cfg[i])) - (2 * ((max_acc) * acc_time_square / 2))) / max_vel_profile[
                    i])
            print("Total Time 2", total_time)
        print("1: ", max_acc)
        print("2: ", total_time)
    # print("3: ",)
    for i in range(0, NUM_JOINTS):

        print("Total time of i", i)

        total_time_float = total_time[i]
        print("Total Time Float 2: ", total_time_float)
        print("Looking at step time", step_time)
        t_count[i] = math.ceil(total_time[i] / step_time)
        print("t_count", t_count)
        print("t_count_Max", t_count_max)
        if (t_count_max < (t_count[i])):
            t_count_max = (t_count[i])
            print("t_count Maximum", t_count_max)

    theta = [[0] * 1000] * NUM_JOINTS  # do we convert to double type?
    sync = [True]

    ##Synchronous PTP
    joint_no = 0
    new_limit_acc = [0] * NUM_JOINTS
    new_limit_vel = [0] * NUM_JOINTS

    for i in range(0, NUM_JOINTS):
        if (t_duration_max < (total_time[i])):
            t_duration_max = (total_time[i])

    for i in range(0, NUM_JOINTS):  # the c++ code says ++i as increment, confirm for python
        max_acc = (max_vel_profile[i] / acc_time)

        t_c = [((0.5 * (t_duration_max)) - 0.5 * math.sqrt(
            ((((pow(t_duration_max, 2)) * max_acc) - (4 * (end_cfg[i] - start_cfg[i]))) / max_acc)))]
        # print("t_c",t_c)
        # t_c_float=float(t_c)
        # print("t_c_float:", t_c_float)

        print("t_duration_max: ", t_duration_max)
        new_limit_vel = [((abs(start_cfg[i] - end_cfg[i])) - (t_c * t_c * max_acc)) / (t_duration_max - (2 * t_c))]
        t = 0
        test[i] = check_speed_plateau_sync(start_cfg[i], end_cfg[i], new_limit_vel[i], t_c)

        for t_no in range(0, math.ceil(t_duration_max / step_time) + 1):
            theta[t_no][i] = computeThetaPTPSync(t, start_cfg[i], end_cfg[i], new_limit_vel[i], test[i], t_c,
                                                 t_duration_max)
            t = t + step_time

    for i in range(t_count_max + 1):
        solutions = [theta[i][0], theta[i][1], theta[i][2], theta[i][3], theta[i][4], theta[i][5], theta[i][6]]
        print(solutions)
        return solutions


start = [0, 45, 0, 65, -160, 45, 85]
end = [150, 250, 65, 0, -30, 150, 85]
get_ptp_trajectory(start, end)


### End of changes ###
                
import numpy as np
import math
from decimal import Decimal

##acceleration_time  and step_time in second
acc_time = 0.05
step_time = 0.01

##velocity profile in degree per second (changed for KUKA iiwa7 LBR R800)
max_vel_profile = [98.0, 98.0, 100.0, 130.0, 140.0, 180.0, 180.0]


def computeThetaPTPSync(t, start, end, vel, speed_plateau, tc, t_duration_max):

    if start == end:
        return end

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
            total_time = np.double(t_duration_max)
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
            total_time = np.double(t_duration_max)
            if t <= tc:
                return (start - (0.5 * max_acc * (pow(t, 2))))
            elif (tc < t) and (t <= (total_time - tc)):
                return (start - ((0.5 * max_acc * (pow(tc, 2))) + ((t - tc) * vel)))
            elif (total_time - tc) < t:
                return (start - ((max_acc * (pow(tc, 2))) + ((total_time - (2 * tc)) * vel) - (
                            0.5 * max_acc * (pow((t - total_time), 2)))))


def check_speed_plateau_sync(start, end, max_vel, t_c):

    if not t_c :
        return False
    else:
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
                return start - (0.5 * max_acc * (pow(t, 2)))
            elif (acc_time < t) and (t <= (total_time - acc_time)):
                return start - ((0.5 * max_acc * (pow(acc_time, 2))) + ((t - acc_time) * max_vel))
            elif (total_time - acc_time) < t:
                return (start - ((max_acc * (pow(acc_time, 2))) + ((total_time - (2 * acc_time)) * max_vel) - (
                            0.5 * max_acc * (pow((t - total_time), 2)))))


## need to convert class/objects from the c++ code
def get_ptp_trajectory(start_cfg, end_cfg,sync):

    acc_time_square = float(acc_time * acc_time)
    NUM_JOINTS = 7

    max_acc = 0
    theta_middle = None
    total_time = []
    t = t_duration_max = t_no = t_count_max = 0

    test = [True] * NUM_JOINTS
    t_count = [0] * NUM_JOINTS
    # max_acc = [0] * NUM_JOINTS
    total_time = [0] * NUM_JOINTS

    for i in range(0, NUM_JOINTS):
        max_acc = (max_vel_profile[i] / acc_time)
        #print("Maximum Accuracy", max_acc)
        theta_middle = abs((end_cfg[i] - start_cfg[i])) / 2
        #print("Theta Middle", theta_middle)
        #print("Test Actual", test)
        test[i] = check_speed_plateau(start_cfg[i], end_cfg[i], max_vel_profile[i])
        #print("Test", test)
        if (test[i]):
            time_middle = (math.sqrt((2 * theta_middle) / max_acc))
            #print("Time Middle", time_middle)
            total_time[i] = (2 * time_middle)
            #print("Total Time", total_time)
        else:
            #print("Accuracy Time", acc_time)
            #print(type(acc_time))
            total_time[i] = (2 * acc_time) + (
                        (abs((end_cfg[i] - start_cfg[i])) - (2 * ((max_acc) * acc_time_square / 2))) / max_vel_profile[i])
            #print("Total Time 2", total_time)
        #print("1: ", max_acc)
        #print("2: ", total_time)
    # print("3: ",)
    for i in range(NUM_JOINTS):
        print("Total time of i", i)

        total_time_float = total_time[i]
        #print("Total Time Float 2: ", total_time_float)
        #print("Looking at step time", step_time)
        t_count[i] = math.ceil(total_time[i] / step_time)
        #print("t_count", t_count)
        #print("t_count_Max", t_count_max)
        if (t_count_max < (t_count[i])):
            t_count_max = (t_count[i])
            #print("t_count Maximum", t_count_max)

    theta = np.ndarray([t_count_max,NUM_JOINTS])

    if not sync:
        #Async PTP
        for i in range(NUM_JOINTS):
            t=0
            for t_no in range(t_count[i]):
                theta[t_no][i] = computeTheta(t,start[i],end[i],max_vel_profile[i],test[i])
                t=t+step_time
            for j in range(t_count[i],t_count_max):
                theta[j][i]=theta[j-1][i]
    else:
        ##Synchronous PTP
        joint_no = 0
        new_limit_acc = [0]*NUM_JOINTS
        new_limit_vel = [0]*NUM_JOINTS

        for i in range(NUM_JOINTS):
            if (t_duration_max < (total_time[i])):
                t_duration_max = (total_time[i])

        for i in range(NUM_JOINTS):  # the c++ code says ++i as increment, confirm for python
            max_acc = (max_vel_profile[i] / acc_time)

            t_c = ((0.5 * (t_duration_max)) - 0.5 * math.sqrt(
                ((((pow(t_duration_max, 2)) * max_acc) - (4 * (end_cfg[i] - start_cfg[i]))) / max_acc)))
            print("t_c",t_c)
            # t_c_float=float(t_c)
            # print("t_c_float:", t_c_float)
            print("t_duration_max: ", t_duration_max)

            new_limit_vel[i] =((abs(start_cfg[i] - end_cfg[i])) - (t_c * t_c * max_acc)) / (t_duration_max - (2 * t_c))
            t = 0
            test[i] = check_speed_plateau_sync(start_cfg[i], end_cfg[i], new_limit_vel[i], t_c)

            for t_no in range(math.ceil(t_duration_max / step_time)):

                theta[t_no][i] = computeThetaPTPSync(t, start_cfg[i], end_cfg[i], new_limit_vel[i], test[i], t_c,
                                                     t_duration_max)
                t = t + step_time

            if (((abs(end[i] - start[i]) / t_duration_max) <= abs(max_vel_profile[i])) and
                    ((abs(max_vel_profile[i])) <= (2 * abs(end[i] - start[i]) / t_duration_max))):
                t_c = ((start[i] - end[i] + (max_vel_profile[i] * t_duration_max)) / max_vel_profile[i])
                new_limit_acc[i] = (pow(max_vel_profile[i], 2) / (start[i] - end[i]) + (max_vel_profile[i] * t_duration_max))
    solutions = np.ndarray([t_count_max,NUM_JOINTS])
    for i in range(t_count_max):
        solutions[i]=[theta[i][0], theta[i][1], theta[i][2], theta[i][3], theta[i][4], theta[i][5], theta[i][6]]
        if i == t_count_max-1:
            solutions[i] = end
    print(solutions)
    print(np.ndarray.tolist(solutions))


start = [0, 45, 0, 65, -160, 45, 85]
end = [150, 250, 65, 0, -30, 150, 85]
get_ptp_trajectory(start, end,sync=True)

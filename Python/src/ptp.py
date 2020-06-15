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



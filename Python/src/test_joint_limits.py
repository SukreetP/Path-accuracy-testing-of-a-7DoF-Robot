import random, math
"""
Input_param: a1,a2...a7 are joint angles in degree..Obtained from functional_workspace module(functional_workspace.py)
Output: True if value withing the range and False if value out of range
Condition: For corresponding axis joint limit values are: [±170°,±120°,±170°,±120°,±170°,±120°,±175°]
"""


min_joint_limits = [-170,-120,-170,-120,-170,-120,-175]
max_joint_limits = [170,120,170,120,170,120,175]

def monte_carlo_sample_generator(N=500):
# Monte Carlo method of sample generation

    j1 = min_joint_limits[0] + (max_joint_limits[0] - min_joint_limits[0]) * np.random.rand(N, 1)
    j2 = min_joint_limits[1] + (max_joint_limits[1] - min_joint_limits[1]) * np.random.rand(N, 1)
    j3 = min_joint_limits[2] + (max_joint_limits[2] - min_joint_limits[2]) * np.random.rand(N, 1)
    j4 = min_joint_limits[3] + (max_joint_limits[3] - min_joint_limits[3]) * np.random.rand(N, 1)
    j5 = min_joint_limits[4] + (max_joint_limits[4] - min_joint_limits[4]) * np.random.rand(N, 1)
    j6 = min_joint_limits[5] + (max_joint_limits[5] - min_joint_limits[5]) * np.random.rand(N, 1)
    j7 = min_joint_limits[6] + (max_joint_limits[6] - min_joint_limits[6]) * np.random.rand(N, 1)


   # j1 = j1_min + (j1_max - j1_min) * np.random.rand(N, 1)
    #j2 = j2_min + (j2_max - j2_min) * np.random.rand(N, 1)
    # j3 = j3_min + (j3_max - j3_min) * np.random.rand(N, 1)
    # j4 = j4_min + (j4_max - j4_min) * np.random.rand(N, 1)
    # j5 = j5_min + (j5_max - j5_min) * np.random.rand(N, 1)
    # j6 = j6_min + (j6_max - j6_min) * np.random.rand(N, 1)
    # j7 = j7_min + (j7_max - j7_min) * np.random.rand(N, 1)


    def transformation_matrix(a, b, c, d):
        matrix = np.asarray([[math.cos(d), -(math.sin(d) * math.cos(b)),
                          math.sin(d) * math.sin(b), a * math.cos(b)],
                         [math.sin(d), math.cos(d) * math.cos(b),
                          -(math.cos(d) * math.sin(b)), a * math.sin(b)],
                         [0, math.sin(b), math.cos(b), c],
                         [0, 0, 0, 1]])
        return matrix


    for i in range(1, N):
        A1 = transformation_matrix(a1, alpha_1, d_1, j1[i])
        A2 = transformation_matrix(a2, alpha_2, d_2, j2[i])
        A3 = transformation_matrix(a3, alpha_3, d_3, j3[i])
        A4 = transformation_matrix(a4, alpha_4, d_4, j4[i])
        A5 = transformation_matrix(a5, alpha_5, d_5, j5[i])
        A6 = transformation_matrix(a6, alpha_6, d_6, j6[i])
        A7 = transformation_matrix(a7, alpha_7, d_7, j7[i])

    return [A1,A2,A3,A4,A5,A6,A7]

joint_angles = monte_carlo_sample_generator()  # this would be list of joint angles
A1 = joint_angles.pop(0)
A2 = joint_angles.pop(1)
A3 = joint_angles.pop(2)
A4 = joint_angles.pop(3)
A5 = joint_angles.pop(4)
A6 = joint_angles.pop(5)
A7 = joint_angles.pop(6)

"""Test is divided into lower and upper limit for all the joints...For a particular joint, the range is randomized...Not sure if this is necessary at all"""

def test_joint_limit1_lower(A1,A2,A3,A4,A5,A6,A7):
    if a1 in random.randrange(-170,-120) and a2 in range(-120,121) and a3 in range(-170,171) and a4 in range(-120,121) and a5 in range(-170,171) and a6 in range(-120,121) and a7 in range(-175,176):
        #print "feasible"
        return True
    else:
        #print "Not feasible"
        return False

def test_joint_limit1_upper(A1,A2,A3,A4,A5,A6,A7):
    if a1 in random.randrange(120,170) and a2 in range(-120,121) and a3 in range(-170,171) and a4 in range(-120,121) and a5 in range(-170,171) and a6 in range(-120,121) and a7 in range(-175,176):
        #print "feasible"
        return True
    else:
        #print "Not feasible"
        return False


def test_joint_limit2_lower(A1, A2, A3, A4, A5, A6, A7):
    if a1 in range(-170, 171) and a2 in random.randrange(-120,-70) and a3 in range(-170, 171) and a4 in range(-120,
                                                                                                     121) and a5 in range(
            -170, 171) and a6 in range(-120, 121) and a7 in range(-175, 176):
        # print "feasible"
        return True
    else:
        # print "Not feasible"
        return False


def test_joint_limit2_upper(A1, A2, A3, A4, A5, A6, A7):
    if a1 in range(-170, 171) and a2 in random.randrange(70, 121) and a3 in range(-170, 171) and a4 in range(-120,
                                                                                                   121) and a5 in range(
            -170, 171) and a6 in range(-120, 121) and a7 in range(-175, 176):
        # print "feasible"
        return True
    else:
        # print "Not feasible"
        return False

def test_joint_limit3_lower(A1, A2, A3, A4, A5, A6, A7):
    if a1 in range(-170, -171) and a2 in range(-120,121) and a3 in random.randrange(-170, -120) and a4 in range(-120,
                                                                                                     121) and a5 in range(
            -170, 171) and a6 in range(-120, 121) and a7 in range(-175, 176):
        # print "feasible"
        return True
    else:
        # print "Not feasible"
        return False


def test_joint_limit3_upper(A1, A2, A3, A4, A5, A6, A7):
    if a1 in range(-170, 171) and a2 in range(-120, 121) and a3 in random.randrange(120, 171) and a4 in range(-120,
                                                                                                   121) and a5 in range(
            -170, 171) and a6 in range(-120, 121) and a7 in range(-175, 176):
        # print "feasible"
        return True
    else:
        # print "Not feasible"
        return False

def test_joint_limit4_lower(A1, A2, A3, A4, A5, A6, A7):
    if a1 in range(-170, -171) and a2 in range(-120,121) and a3 in range(-170, 170) and a4 in random.randrange(-120,
                                                                                                     -70) and a5 in range(
            -170, 171) and a6 in range(-120, 121) and a7 in range(-175, 176):
        # print "feasible"
        return True
    else:
        # print "Not feasible"
        return False


def test_joint_limit4_upper(A1, A2, A3, A4, A5, A6, A7):
    if a1 in range(-170, 171) and a2 in range(-120, 121) and a3 in range(-170, 171) and a4 in random.randrange(70,
                                                                                                   121) and a5 in range(
            -170, 171) and a6 in range(-120, 121) and a7 in range(-175, 176):
        # print "feasible"
        return True
    else:
        # print "Not feasible"
        return False

def test_joint_limit5_lower(A1, A2, A3, A4, A5, A6, A7):
    if a1 in range(-170, -171) and a2 in range(-120,121) and a3 in range(-170, 170) and a4 in range(-120,
                                                                                                     120) and a5 in random.randrange(
            -170,-120) and a6 in range(-120, 121) and a7 in range(-175, 176):
        # print "feasible"
        return True
    else:
        # print "Not feasible"
        return False


def test_joint_limit5_upper(A1, A2, A3, A4, A5, A6, A7):
    if a1 in range(-170, 171) and a2 in range(-120, 121) and a3 in range(-170, 171) and a4 in range(-120,
                                                                                                   121) and a5 in random.randrange(
            120, 171) and a6 in range(-120, 121) and a7 in range(-175, 176):
        # print "feasible"
        return True
    else:
        # print "Not feasible"
        return False

def test_joint_limit6_lower(A1, A2, A3, A4, A5, A6, A7):
    if a1 in range(-170, -171) and a2 in range(-120,121) and a3 in range(-170, 170) and a4 in range(-120,
                                                                                                     120) and a5 in range(
            -170,170) and a6 in random.randrange(-120, -70) and a7 in range(-175, 176):
        # print "feasible"
        return True
    else:
        # print "Not feasible"
        return False


def test_joint_limit6_upper(A1, A2, A3, A4, A5, A6, A7):
    if a1 in range(-170, 171) and a2 in range(-120, 121) and a3 in range(-170, 171) and a4 in range(-120,
                                                                                                   121) and a5 in range(
            -170, 171) and a6 in random.randrange(70, 121) and a7 in range(-175, 176):
        # print "feasible"
        return True
    else:
        # print "Not feasible"
        return False

def test_joint_limit7_lower(A1, A2, A3, A4, A5, A6, A7):
    if a1 in range(-170, -171) and a2 in range(-120,121) and a3 in range(-170, -125) and a4 in range(-120,
                                                                                                     120) and a5 in range(
            -170,170) and a6 in range(-120, 120) and a7 in random.randrange(-175, 176):
        # print "feasible"
        return True
    else:
        # print "Not feasible"
        return False


def test_joint_limit7_upper(A1, A2, A3, A4, A5, A6, A7):
    if a1 in range(-170, 171) and a2 in range(-120, 121) and a3 in random.randrange(-170, 171) and a4 in range(-120,
                                                                                                   121) and a5 in range(
            -170, 171) and a6 in range(-120, 121) and a7 in range(125, 176):
        # print "feasible"
        return True
    else:
        # print "Not feasible"
        return False


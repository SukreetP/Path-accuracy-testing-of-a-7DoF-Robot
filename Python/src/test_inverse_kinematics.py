import pytest
import numpy
import math,cmath
from src import transformations as transform
from src.inverse_kinematics import InverseKinematics


cfg_test = [30 * math.pi / 180, -45 * math.pi / 180, 60 * math.pi / 180, 75 * math.pi / 180, -20 * math.pi / 180, 95 * math.pi / 180, -80 * math.pi / 180]


def test_inverse_kinematics():
    cfg_to_radians_test = transform.convert_degree_to_radians(cfg_test)

    #TEST 1:
    gc = [-1, 1, 1]
    x = InverseKinematics(-299.08957306, -542.70041488, 678.83033423, 0.02228755, -0.32473277, 0.09474228,gc,cfg_to_radians_test,90)
    trajectory_received = x.inverseKinematics()
    trajectory_test = [103.4592,  -74.0793, -102.6432,   75,   83.2529,   56.2043,  -21.7825]
    assert trajectory_test == trajectory_received


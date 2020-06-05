import pytest
import numpy
import math
from src import transformations as transform
from src.direct_kinematics import DirectKinematics

cfg_test = [30,-45,60,75,-20,95,-80]


def test_direct_kinematics():
    # Given:
    #Creates an object 'x' of class Direct Kinematics.
    cfg_to_radians_test = transform.convert_degree_to_radians(cfg_test)
    x = DirectKinematics(cfg_to_radians_test)
    # Then:
    # Tests functions corresponding to forward_kinematics.
    sixDPos_test = x.forward_kinematics()
    # When:
    assert sixDPos_test[0] == -2.99089e+02
    assert sixDPos_test[1] == -5.42700e+02
    assert sixDPos_test[2] == 6.78830e+02
    assert sixDPos_test[3] == 0.0222
    assert sixDPos_test[4] == -0.3247
    assert sixDPos_test[5] == 0.0947
    #Asserts test values to check upto 3 decimal places in case of Pose and 4 decimal places in case of Orientation.

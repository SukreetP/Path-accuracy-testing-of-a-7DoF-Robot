import pytest
import numpy
import math
from src.direct_kinematics import DirectKinematics

cfg_test = [30,-45,60,75,-20,95,-80]


def test_direct_kinematics():
    x = DirectKinematics(cfg_test)
    sixDPos_test = x.forward_kinematics()
    assert sixDPos_test[0] == -2.99089600e+02
    assert sixDPos_test[1] == -5.42700400e+02
    assert sixDPos_test[2] == 6.78830300e+02
    assert sixDPos_test[3] == 0.02226544919066524
    assert sixDPos_test[4] == -0.32477968875692476
    assert sixDPos_test[5] == 0.09478664774845379


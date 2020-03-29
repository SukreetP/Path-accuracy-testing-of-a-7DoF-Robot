#define _USE_MATH_DEFINES

#include "ctrl/postypes/TMatrix.cpp"
#include "ctrl/postypes/TMatrix.h"
#include <math.h>
#include "fw_kinematics.h"


double d[8] = {0, 0.34, 0, 0.40, 0,0.40, 0, 0.126};
double a[8] =  {0,0,0,0,0,0,0,0};
double al[8] = {0, (M_PI/2),(M_PI/2),(M_PI/2),(-M_PI/2),(-M_PI/2),(M_PI/2),0}; //recheck everything again


SixDPos* FwKinematics::get_fw_kinematics(Configuration *_cfg)
{
    //TODO: IMPLEMENT the computation of the forward kinematics and derive position and euler angles. Keep in mind your
    //                definition of the rotations and whether you are working in deg or rad as well as in m or cm.

    //std::array<double, NUM_JOINTS> theta = _cfg->get_configuration();
    double j0=0;
    double j1 = _cfg->get_configuration()[0];
    double j2 = _cfg->get_configuration()[1];
    double j3 = _cfg->get_configuration()[2];
    double j4 = _cfg->get_configuration()[3];
    double j5 = _cfg->get_configuration()[4];
    double j6 = _cfg->get_configuration()[5];
    double j7 = _cfg->get_configuration()[6];
    def Transformation_matrix(theta, i):
    m_transformation = np.asarray([[math.cos(theta),(-math.sin(theta))*(math.cos(al[i])),(math.sin(theta))*(math.sin(al[i])), a[i]*(math.cos(theta))],
    [math.sin(theta),(math.cos(theta))*math.cos(al[i]),(-math.cos(theta))*math.sin(al[i]),a[i]*math.sin(theta)],
    [0, math.sin(al[i]),math.cos(al[i]),d[i]],
    [0, 0, 0, 1]])


    return m_transformation


    TMatrix* TMatrix0 = new class TMatrix(cos(j0), -sin(j0) * cos(M_PI), sin(j0) * sin(M_PI), 0 * cos(j0 + 0),
                                          sin(j0 + 0), cos(j0 + 0) * cos(M_PI), (-cos(j0 + 0) * sin(M_PI)), 0 * sin(0 + 0),
                                          0, sin(M_PI), cos(M_PI), 645, 0, 0, 0, 1);
    TMatrix* TMatrix1 = new class TMatrix(cos(j1 + 0), -sin(j1 + 0) * cos(M_PI_2), sin(j1 + 0) * sin(M_PI_2), 330 * cos(j1 + 0),
                                          sin(j1 + 0), cos(j1 + 0) * cos(M_PI_2), (-cos(j1 + 0) * sin(M_PI_2)), 330 * sin(j1 + 0),
                                          0, sin(M_PI_2), cos(M_PI_2), 0, 0, 0, 0, 1);
    TMatrix* TMatrix2 = new class TMatrix(cos(j2 + 0), -sin(j2 + 0) * cos(0), sin(j2 + 0) * sin(0), 1150 * cos(j2 + 0),
                                          sin(j2 + 0), cos(j2 + 0) * cos(0), (-cos(j2 + 0) * sin(0)), 1150 * sin(j2 + 0),
                                          0, sin(0), cos(0), 0, 0, 0, 0, 1);
    TMatrix* TMatrix3 = new class TMatrix(cos(j3 + -M_PI_2), -sin(j3 + -M_PI_2) * cos(M_PI_2), sin(j3 + -M_PI_2) * sin(M_PI_2), 115 * cos(j3 + -M_PI_2),
                                          sin(j3 + -M_PI_2), cos(j3 + -M_PI_2) * cos(M_PI_2), (-cos(j3 + -M_PI_2) * sin(M_PI_2)), 115 * sin(j3 + -M_PI_2),
                                          0, sin(M_PI_2), cos(M_PI_2), 0, 0, 0, 0, 1);
    TMatrix* TMatrix4 = new class TMatrix(cos(j4 + 0), -sin(j4 + 0) * cos(-M_PI_2), sin(j4 + 0) * sin(-M_PI_2), 0 * cos(j4 + 0),
                                          sin(j4 + 0), cos(j4 + 0) * cos(-M_PI_2), (-cos(j4 + 0) * sin(-M_PI_2)), 0 * sin(j4 + 0),
                                          0, sin(-M_PI_2), cos(-M_PI_2), -1220, 0, 0, 0, 1);
    TMatrix* TMatrix5 = new class TMatrix(cos(j5 + 0), -sin(j5 + 0) * cos(M_PI_2), sin(j5 + 0) * sin(M_PI_2), 0 * cos(j5 + 0),
                                          sin(j5 + 0), cos(j5 + 0) * cos(M_PI_2), (-cos(j5 + 0) * sin(M_PI_2)), 0 * sin(j5 + 0),
                                          0, sin(M_PI_2), cos(M_PI_2), 0, 0, 0, 0, 1);
    TMatrix* TMatrix6 = new class TMatrix(cos(j6 + M_PI), -sin(j6 + M_PI) * cos(M_PI), sin(j6 + M_PI) * sin(M_PI), 0 * cos(j6 + M_PI),
                                          sin(j6 + M_PI), cos(j6 + M_PI) * cos(M_PI), (-cos(j6 + M_PI) * sin(M_PI)), 0 * sin(j6 + M_PI),
                                          0, sin(M_PI), cos(M_PI), -215, 0, 0, 0, 1);
    TMatrix* TMatrix7 = new class TMatrix(cos(j7 + M_PI), -sin(j7 + M_PI) * cos(M_PI), sin(j7 + M_PI) * sin(M_PI), 0 * cos(j7 + M_PI),
                                          sin(j7 + M_PI), cos(j7 + M_PI) * cos(M_PI), (-cos(j7 + M_PI) * sin(M_PI)), 0 * sin(j7 + M_PI),
                                          0, sin(M_PI), cos(M_PI), -215, 0, 0, 0, 1);




    //Identity matrix creation
    double n = 1;
    double m = 0;
    TMatrix* resultTMatrix = new class TMatrix(n, m, m, m, m, n, m, m, m, m, n, m, m, m, m, n);

    // matrix multiplication calls
    TMatrix* resultTMatrix1 = new class TMatrix(TMatrix0, resultTMatrix);
    TMatrix* resultTMatrix2 = new class TMatrix(TMatrix1, resultTMatrix);
    TMatrix* resultTMatrix3 = new class TMatrix(TMatrix2, resultTMatrix);
    TMatrix* resultTMatrix4 = new class TMatrix(TMatrix3, resultTMatrix);
    TMatrix* resultTMatrix5 = new class TMatrix(TMatrix4, resultTMatrix);
    TMatrix* resultTMatrix6 = new class TMatrix(TMatrix5, resultTMatrix);
    TMatrix* resultTMatrix7 = new class TMatrix(TMatrix6, resultTMatrix);
    TMatrix* resultTMatrix8 = new class TMatrix(TMatrix7, resultTMatrix);

    // cout<<resultTMatrix7->get_matrix();
    double res_transformMatrix[4][4];
    res_transformMatrix[0][0] = (*resultTMatrix->get_matrix());

    // assigning rotation matrix values and positions x,y,z
    double r11 = res_transformMatrix[0][0];
    double r21 = res_transformMatrix[1][0];
    double r31 = res_transformMatrix[2][0];
    double r32 = res_transformMatrix[2][1];
    double r33 = res_transformMatrix[2][2];

    double x = res_transformMatrix[0][3];
    double y = res_transformMatrix[1][3];
    double z = res_transformMatrix[2][3];

    double a = atan2(r32, r33) * 180 / M_PI;
    double b = -asin(r31) * 180 / M_PI;
    double c = atan2(r21, r11) * 180 / M_PI;


    return new SixDPos(x, y, z, a, b, c);

}

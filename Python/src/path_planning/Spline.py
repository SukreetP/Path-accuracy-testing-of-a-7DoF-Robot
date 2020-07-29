def deCasteljau_algorithm (self, p1, p2, p3, p4):

'''Input: p1: Start point,p2 & p3 control points and p4 end point..Input as tuple or list of tuple

Output: Points in the cubic curve
Comment: 4 points are needed for cubic Bézier curve'''
     lp = []
     lp.append(p1)
    for i in range(self._TOTAL_SEGMENTS):
        t = i / self._TOTAL_SEGMENTS  # eg. Total segment=20
        t2 = t * t
        t3 = t2 * t
        mt = 1 - t
        mt2 = mt * mt
        mt3 = mt2 * mt
        x, y = int(p1.x * mt3 + 3 * p2.x * mt2 * t + 3 * p3.x * mt * t2 + p4.x * t3), int(p1.y * mt3 + 3 * p2.y * mt2 * t + 3 * p3.y * mt * t2 + p4.y * t3)
        lp.append(Point(x, y))    # Suppose to create a tuple (x,y) and append to list 'lp'
return lp
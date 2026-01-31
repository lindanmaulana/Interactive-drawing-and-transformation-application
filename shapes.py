import numpy as np


class Shape:
    def __init__(self, points):
        self.points = np.array(points)


    def transform(self, matrix):
        ones = np.ones((self.points.shape[0], 1))
        points_homo = np.hstack([self.points, ones])
        transformed_homo = points_homo @ matrix.T
        self.points = transformed_homo[:, :2]

    def draw(self, ax):
        x, y = zip(*(list(self.points) + [self.points[0]]))
        ax.plot(x, y)

def square(size=2):
    s = size / 2
    return Shape([[-s, -s], [s, -s], [s, s], [-s, s]])

def rectangle(w=4, h=2):
    w, h = w / 2, h / 2
    return Shape([[-w, -h], [w, -h], [w, h], [-w, h]])

def triangle():
    return Shape([[0, 2], [-2, -2], [2, -2]])

def trapezoid():
    return Shape([[-3, -2], [3, -2], [2, 2], [-2, 2]])

def circle(r=2, n=50):
    theta = np.linspace(0, 2*np.pi, n)
    points = np.c_[r*np.cos(theta), r*np.sin(theta)]
    return Shape(points)
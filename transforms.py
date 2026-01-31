import numpy as np


def scale(sx, sy):
    return np.array([
    [sx, 0, 0],
    [0, sy, 0],
    [0, 0, 1]
    ])


def rotate(angle_deg):
    rad = np.radians(angle_deg)
    return np.array([
    [np.cos(rad), -np.sin(rad), 0],
    [np.sin(rad), np.cos(rad), 0],
    [0, 0, 1]
    ])


def reflect(axis='x'):
    if axis.lower() == 'x':
        return np.array([
            [1, 0, 0],
            [0, -1, 0],
            [0, 0, 1]
        ])
    else:
        return np.array([
            [-1, 0, 0],
            [0, 1, 0],
            [0, 0, 1]
        ])
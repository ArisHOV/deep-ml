import numpy as np
def classify(point, known_points, labels):
    # point: a new fruit, [size, redness]
    # known_points: fruits you already know, one [size, redness] each
    # labels: their names, e.g. "apple"
    # return the label of the known fruit it's most like
    point, known_points = np.array(point), np.array(known_points)
    dist = np.sum(np.square(known_points - point), axis=1)
    min_idx = np.argmin(dist)
    return labels[min_idx]
import numpy as np
def average_speed(speeds):
    # speeds: one per leg, in km/h; every leg is the same distance
    # return one speed for the whole trip
    n = len(speeds)
    speeds = np.array(speeds)

    return n / np.sum(1 / speeds)    

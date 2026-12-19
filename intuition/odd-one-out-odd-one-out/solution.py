import numpy as np

def oddness(value, readings):
    # value: one reading to judge
    # readings: every sensor's reading, value included
    # return how unusual value is (0 = typical)
    median = np.median(readings)
    num = np.abs(value - median)
    denom = np.median(np.abs(readings - median))
    return num / denom

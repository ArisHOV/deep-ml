import numpy as np
def best_guess(readings, wobbles):
    # readings: what each thermometer says, in degrees
    # wobbles: how much each one typically misses by
    # return one best estimate of the temperature
    readings = np.array(readings)
    wobbles = np.array(wobbles)
    wobbles = np.square(1.0 / wobbles)

    wobbles = wobbles / np.sum(wobbles)

    return np.sum(readings * wobbles)


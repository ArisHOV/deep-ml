import numpy as np
def spread(values):
    # values: a list of numbers
    # return how spread out they are (0 if all the same)
    values = np.array(values)
    return np.sqrt(np.mean(np.square(values - np.mean(values))))

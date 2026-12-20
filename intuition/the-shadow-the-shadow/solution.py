import numpy as np
def shadow(arrow, direction):
    # arrow, direction: [across, up], e.g. [3, 4] and [1, 0]
    # return how far the arrow's shadow reaches along the direction
    # (negative if it falls backward)
    arrow_len =  np.linalg.norm(arrow)
    denom = np.linalg.norm(arrow) * np.linalg.norm(direction)
    cos = float(np.dot(arrow, direction) / denom)
    return cos * arrow_len

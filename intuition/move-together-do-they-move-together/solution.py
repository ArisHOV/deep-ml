import numpy as np
def together(xs, ys):
    # xs, ys: two lists of the same length, e.g. hours studied and test scores
    # return one number: how much they move together
    corr_matrix = np.corrcoef(xs, ys)
    return corr_matrix[0, 1]

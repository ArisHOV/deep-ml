import numpy as np
def encode(color, all_colors):
    # color: one of all_colors, e.g. "green"
    # all_colors: every color there is, e.g. ["red", "green", "blue"]
    # return a list of numbers for this color
    color_code = np.zeros(len(all_colors), dtype=np.int32)

    for i, curr_col in enumerate(all_colors):
        if color == curr_col:
            color_code[i] = 1
            break
    return color_code


    

import numpy as np
def standout(score, class_scores):
    # score: one student's mark
    # class_scores: every mark in their class, theirs included
    # return how unusual it is: 0 = average, positive = above
    class_scores = np.array(class_scores)
    avg_score = np.mean(class_scores)
    std = np.std(class_scores)
    return (score - avg_score) / std   

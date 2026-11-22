import numpy as np

def honest_score(predictions, answers, trained_on):
    unseen = trained_on == 0
    if unseen.sum() == 0:
        return 0.0
    return float(np.mean(predictions[unseen] == answers[unseen]))
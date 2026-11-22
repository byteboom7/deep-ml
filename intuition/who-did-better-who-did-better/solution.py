def standout(score, class_scores):
    centre = sum(class_scores) / len(class_scores)
    sd = (sum((s - centre) ** 2 for s in class_scores) / len(class_scores)) ** 0.5
    if sd == 0:
        return 0
    return (score - centre) / sd
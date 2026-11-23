def fit_score(actual, predicted):
    average = sum(actual) / len(actual)
    model_misses = sum((a - p) ** 2 for a, p in zip(actual, predicted))
    average_misses = sum((a - average) ** 2 for a in actual)
    return 1 - model_misses / average_misses
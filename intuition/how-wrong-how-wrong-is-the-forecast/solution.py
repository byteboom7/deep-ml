def wrongness(forecast, actual):
    if not forecast:
        return 0
    mean_sq = sum((f - a) ** 2 for f, a in zip(forecast, actual)) / len(forecast)
    return mean_sq ** 0.5

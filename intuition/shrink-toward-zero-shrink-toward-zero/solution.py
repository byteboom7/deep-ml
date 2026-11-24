def careful_slope(xs, ys, caution):
    if len(xs) == 0:
        return 0
    if caution:
        return sum(x * y for x, y in zip(xs, ys)) / (sum(x * x for x in xs) + caution)
    else:
        return sum(x * y for x, y in zip(xs, ys)) / sum(x * x for x in xs) 


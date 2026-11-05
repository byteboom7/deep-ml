def best_slope(xs, ys):
    top = sum(x * y for x, y in zip(xs, ys))
    bottom = sum(x * x for x in xs)
    if bottom == 0:
        return 0
    return top / bottom

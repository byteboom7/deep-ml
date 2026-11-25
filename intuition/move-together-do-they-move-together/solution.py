from math import sqrt

def together(xs, ys):
    mx = sum(xs) / len(xs)
    my = sum(ys) / len(ys)

    total = 0
    for x, y in zip(xs, ys):
        total += (x - mx) * (y - my)

    sx = sqrt(sum((x - mx) ** 2 for x in xs))
    sy = sqrt(sum((y - my) ** 2 for y in ys))

    return total / (sx * sy)
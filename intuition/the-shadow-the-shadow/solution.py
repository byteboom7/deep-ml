def shadow(arrow, direction):
    dot = arrow[0] * direction[0] + arrow[1] * direction[1]
    length = (direction[0] ** 2 + direction[1] ** 2) ** 0.5
    if length == 0:
        return 0
    return dot / length

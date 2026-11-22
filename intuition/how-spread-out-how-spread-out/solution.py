def spread(values):
    centre = sum(values) / len(values)
    squared_gaps = [(v - centre) ** 2 for v in values]
    return (sum(squared_gaps) / len(squared_gaps)) ** 0.5
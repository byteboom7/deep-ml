def average_growth(factors):
    sum = 1
    for i in range(len(factors)):
        sum *= factors[i] 
    return sum ** (1/len(factors))

def fair_price(payouts, chances):
    sum = 0
    for i in range(len(payouts)):
        sum += payouts[i] * chances[i]
    return sum



    
from math import comb

def chance_of_heads(flips, heads, p):
    orders = comb(flips, heads)
    one_order = p**heads * (1 - p)**(flips - heads)
    return orders * one_order


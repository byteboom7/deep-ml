import math

def weight_size(inputs_per_unit, relu):
    if relu == True:
        return math.sqrt(2 / inputs_per_unit)
    if relu == False:
        return 1/(inputs_per_unit)**0.5



def final_grade(scores, weights):
    w_sum = 0
    for i in weights:
        w_sum += i
    sum = 0
    for j in range(len(scores)):
        sum += scores[j] * (weights[j]/w_sum)
    return sum

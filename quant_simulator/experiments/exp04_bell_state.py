import numpy as np
import matplotlib.pyplot as plt
from states import new_state
from measurements import measure

def sample(state):
    sample_amount = []
    frequency = []
    results = []
  
    trials = int(input("Give a sample size(Greater than 0): "))
    if trials <= 0:
        raise ValueError("Invalid sample size")

    for _ in range(trials):
        outcome, collapsed_state = measure(state, True)
        results.append(outcome)
        
    sample_amount.append(collapsed_state)
    
    zero_c, one_c, two_c, three_c = results.count(0), results.count(1), results.count(2), results.count(3)
    zero_f, one_f, two_f, three_f = zero_c/len(results), one_c/len(results), two_c/len(results), three_c/len(results)
        
    frequency.extend([zero_f, one_f, two_f, three_f])
    print(frequency)
    
    return list(sample_amount), list(frequency)

sample_size, observed_result = sample(new_state)

print(sample_size, observed_result)
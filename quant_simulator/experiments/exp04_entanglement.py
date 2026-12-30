import numpy as np
import matplotlib.pyplot as plt
from global_vars import CNOT, operation_gate
from states import combined_state
from measurements import measure

bell_state = operation_gate @ combined_state
bell_state = CNOT @ bell_state

def sample(state):
    sample_amount = []
    frequency = []
    results = []
  
    trials = int(input("Give a sample size(Greater than 0): "))
    if trials <= 0:
        raise ValueError("Invalid sample size")

    for _ in range(trials):
        outcome = measure(state)
        results.append(outcome)
        
    sample_amount.append(trials)
    
    zero_c, one_c, two_c, three_c = results.count(0), results.count(1), results.count(2), results.count(3)
    zero_f, one_f, two_f, three_f = zero_c/len(results), one_c/len(results), two_c/len(results), three_c/len(results)
        
    frequency.extend([zero_f, one_f, two_f, three_f])
    
    return list(sample_amount), list(frequency)

sample_size, observed_result = sample(bell_state)
print(sample_size, observed_result)

for _ in range(100):
    outcome, collapsed_state = measure(bell_state, True)
    outcome2, second_collapsed_state = measure(collapsed_state, True)
    assert outcome == outcome2

print("Works, both outcomes are equal.", outcome, outcome2)

from circuits import apply_circuit, H, I, CNOT, operation_gate, combined_state
from measurements import measure
from states import check_states, double_one_state
from gates import apply_gate
import numpy as np

rng = np.random.default_rng()

#Entangled bell state
bell_state = apply_circuit(combined_state, [operation_gate, CNOT])
h_tensor = np.kron(H, H)

new_state = apply_circuit(bell_state, [h_tensor])
print(check_states(bell_state, new_state))

#Random mixture selection
trials = 1000
results = []
frequency = []

for _ in range(trials):
    selected_state = rng.choice([double_one_state, combined_state])
    modified_state = apply_circuit(selected_state, [h_tensor])
    outcome = measure(modified_state)
    results.append(outcome)

zero_c, one_c, two_c, three_c = results.count(0), results.count(1), results.count(2), results.count(3)
zero_f, one_f, two_f, three_f = zero_c/len(results), one_c/len(results), two_c/len(results), three_c/len(results)

frequency.extend([zero_f, one_f, two_f, three_f])
print(frequency)
    
    
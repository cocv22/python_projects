from circuits import apply_circuit, check_separability, H, CNOT, operation_gate, combined_state
from states import check_states
import numpy as np

final_state = np.array([1/np.sqrt(2), 0, 0, 1/np.sqrt(2)])
bell_state = apply_circuit(combined_state, [operation_gate, CNOT])
assert check_states(bell_state, final_state), "The two states aren't equal"

reversed_state = apply_circuit(combined_state, [CNOT, operation_gate])
assert check_separability(reversed_state) == True, "State is not separable"

try:
    apply_gate = apply_circuit(combined_state, [H])

except ValueError:
    print("Can't apply gate to the combined state due to the shapes being incompatible.")

else:
    raise AssertionError("Incompatible state multiplication was accepted.")
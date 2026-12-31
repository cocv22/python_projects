from circuits import apply_circuit, H, I, CNOT, operation_gate, combined_state
from states import check_states
from gates import apply_gate
import numpy as np

bell_state = apply_circuit(combined_state, [operation_gate, CNOT])
h_tensor = np.kron(H, H)


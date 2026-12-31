import numpy as np
from gates import apply_gate
from global_vars import H, I, CNOT, operation_gate
from states import check_separability, combined_state

def apply_circuit(state, gates):
    for gate in gates:
        state = apply_gate(state, gate)
    
    return state
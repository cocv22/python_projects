import numpy as np
from states import check_normalization, combined_state
from global_vars import operation_gate, CNOT

def check_unitary(gate):
    con_gate = gate.conj().T
    finalized_gate = con_gate@gate
    
    size = finalized_gate.shape
    size_comparison = np.eye(size[0], size[1], dtype=complex)
    
    return np.allclose(con_gate@gate, size_comparison)

def apply_gate(state, gate):
    if not check_normalization(state) or not check_unitary(gate):
        raise ValueError("Please enter a normalized state and a unitary gate for further computation.")
    
    return gate @ state
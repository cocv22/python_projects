from gates import apply_gate

def apply_circuit(state, gates):
    for gate in gates:
        state = apply_gate(state, gate)
    
    return state
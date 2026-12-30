import numpy as np
from states import check_normalization
from states import new_state

def measure(state, collapse=False):
    if not isinstance(state, np.ndarray):
        raise TypeError("Invalid array format for the qubit state.")
    
    if state.shape != (2,) and state.shape != (4,):
        raise ValueError("Enter a valid shape qubit system.")
    
    if not check_normalization(state):
        raise ValueError("Ensure the state is normalized to do further computations.")
    
    probabilities = np.abs(state)**2
    outcome = np.random.choice(a=np.arange(len(state)), p=probabilities)
    
    if collapse:
        collapsed_state = np.zeros_like(state)
        collapsed_state[int(outcome)] = 1
        
        return int(outcome), collapsed_state
        
    return int(outcome)



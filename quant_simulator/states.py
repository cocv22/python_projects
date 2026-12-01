import numpy as np

one_state = np.array([0, 1], dtype=complex)
zero_state = np.array([1, 0], dtype=complex)

plus_state = (1/np.sqrt(2))*np.array([1, 1], dtype=complex)
unequal_state = np.array([np.sqrt(3)/2, 1/2], dtype=complex)
un_normalized_state = np.array([.3, .4], dtype=complex)

invalid_state = np.array([[1], [0]], dtype=complex)
invalid_array_state = [0, 1]

def check_states(original_state, altered_state):
    return np.allclose(original_state, altered_state)
    
def check_normalization(state):
    probabilities = np.abs(state)**2
    total_probability = np.sum(probabilities)
    
    return np.isclose(total_probability, 1)
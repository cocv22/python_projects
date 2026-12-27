import numpy as np

H = (1/np.sqrt(2))*np.array([[1, 1], [1, -1]], dtype=complex)
I = np.eye(2, 2, dtype=complex)

one_state = np.array([0, 1], dtype=complex)
zero_state = np.array([1, 0], dtype=complex)
operation_gate = np.kron(I, H)

plus_state = (1/np.sqrt(2))*np.array([1, 1], dtype=complex)
unequal_state = np.array([np.sqrt(3)/2, 1/2], dtype=complex)
un_normalized_state = np.array([.3, .4], dtype=complex)

invalid_state = np.array([[1], [0]], dtype=complex)
invalid_array_state = [0, 1]
combined_state = np.array([1, 0, 0, 0], dtype=complex)

def check_states(original_state, altered_state):
    return np.allclose(original_state, altered_state)
    
def check_normalization(state):
    probabilities = np.abs(state)**2
    total_probability = np.sum(probabilities)
    
    return np.isclose(total_probability, 1)

def tensor_product(state1, state2):
    if not check_normalization(state1) or not check_normalization(state2):
        raise ValueError("Ensure the states that were inputed are normalized for further computation.")
    
    product = np.kron(state1, state2)
    if not (check_normalization(product)):
        raise ValueError("Tensor product is not normalized.")
    
    return product

def check_separability(state):
    if len(state) != 4:
        raise ValueError("Ensure the state inputed contains four amplitudes.")
    
    if not check_normalization(state):
        raise ValueError("Ensure the two-qubit state is normalized for further computation.")
    
    alpha, beta, gamma, delta = state
    
    return np.isclose(alpha*delta, beta*gamma)

print(check_separability(combined_state))

print(operation_gate @ combined_state)
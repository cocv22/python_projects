import numpy as np
from states import *
from gates import apply_gate, check_unitary, H, X
from measurements import measure

if __name__ == '__main__':
    first_outcome, collapsed_state = measure(unequal_state, collapse=True)
    expected_state = zero_state if first_outcome == 0 else one_state
    
    try:
        measure(invalid_state)
    except ValueError:
        print("Invalid qubit state.")
    else:
        raise AssertionError("Invalid input has been accepted.")

    try:
        measure(invalid_array_state)
    except TypeError:
        print("Invalid array type for computations.")
    else:
        raise AssertionError("Invalid input has been accepted.")
    
    try:
        measure(un_normalized_state)
    except ValueError:
        print("The quant state isn't normalized.")
    else:
        raise AssertionError("Invalid input has been accepted.")
    
    assert np.allclose(expected_state, collapsed_state)
    print(first_outcome)
    
    second_outcome = measure(collapsed_state)
    assert first_outcome == second_outcome
    print(second_outcome)
    
    print("Unequal state test passed(successful collapse)")
    
    outcome, c_state = measure(one_state, collapse=True)
    assert outcome == 1 and np.allclose(c_state, one_state)
    
    print("Basis state test passed(correctly measured the expected outcome)")
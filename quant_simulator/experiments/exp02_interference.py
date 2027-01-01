import numpy as np
import matplotlib.pyplot as plt
from gates import apply_gate
from states import check_normalization
from global_vars import H

plus_state = (1/np.sqrt(2))*np.array([1, 1], dtype=complex)
minus_state = (1/np.sqrt(2))*np.array([1, -1], dtype=complex)

print("Minus state normalized:", check_normalization(minus_state))
print("Plus state normalized:", check_normalization(plus_state))

transformed_plus = apply_gate(plus_state, H)
print("Transformed plus state:", transformed_plus)

transformed_minus = apply_gate(minus_state, H)
print("Transformed minus state:", transformed_minus)

plus_probabilities = np.abs(transformed_plus)**2
minus_probabilities = np.abs(transformed_minus)**2

print("Plus state probabilities after H:", plus_probabilities)
print("Minus state probabilities after H:", minus_probabilities)

labels = ["plus 0", "plus 1", "minus 0", "minus 1"]
combined_probabilities = np.concatenate((plus_probabilities, minus_probabilities))
print(combined_probabilities)

plt.bar(labels, combined_probabilities)
plt.title("Understanding the effect of quantum interference")
plt.xlabel("Initial state and measured outcome")
plt.ylabel("Measurement Probability")
plt.ylim(0, 1)
plt.show()

import numpy as np
import matplotlib.pyplot as plt
from gates import apply_gate
from states import check_normalization
from global_vars import X, H

initial_state = np.array([1, 0], dtype = complex)
X_transformed_state = apply_gate(initial_state, X)
H_transformed_state = apply_gate(initial_state, H)

print(check_normalization(X_transformed_state))
print(check_normalization(H_transformed_state))

starting_probabilities = np.abs(initial_state)**2
X_probabilities = np.abs(X_transformed_state)**2
H_probabilities = np.abs(H_transformed_state)**2
outcomes = ["0", "1"]

#Plot creation
plt.bar(outcomes, H_probabilities)
plt.title("Probability of outcomes in a zero state after applying H gate.")
plt.xlabel("Measurement Outcomes")
plt.ylabel("Probability")
plt.ylim(0, 1)
plt.show()

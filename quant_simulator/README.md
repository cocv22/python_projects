# Quantum Simulator

## Project Overview

This quantum simulator is being developed to expand my understanding of quantum computing. My interest in this field developed rather suddenly during my time in college, but I've become fascinated by its potential applications in medicine, engineering, mathematics, and scientific research, as well as the ways it could influence future technologies. This growing interest motivated me to begin working on this project.

Through this project, I hope to strengthen my knowledge of quantum computing and improve my programming and mathematical skills. I also hope to collaborate with more experienced individuals, learn from their expertise, and explore new ideas. Ultimately, my goal is to develop the foundation necessary to conduct independent research and potentially contribute to future developments in quantum computing.

Currently, this simulator uses Python and NumPy to represent and manipulate single-qubit quantum states. It supports the application of Pauli-X and Hadamard gates, verifies state normalization and gate unitarity, and simulates quantum measurements and state collapse in the computational basis.

I've also developed tests in main.py and experiments in the experiments/ directory to examine the simulator's behavior. These experiments explore superposition, quantum interference, and the relationship between theoretical measurement probabilities and observed outcomes.

## Features

### Quantum States

Qubit states are represented as normalized two-element complex vectors, with each element describing the amplitude of a computational-basis state. The simulator checks normalization by summing the squared magnitudes of the amplitudes, which correspond to the probabilities of observing each basis state.

### Quantum Gates

The simulator applies the Pauli-X and Hadamard gates as matrix operations on a qubit state. Before applying a gate, it verifies that the state is normalized and the gate is unitary, helping ensure the operation preserves valid quantum-state behavior.

### Quantum Measurement and State Collapse

Measurement samples either computational-basis outcome according to the squared magnitudes of the state's amplitudes. Collapse can be enabled to replace the original state with the basis state matching the measured result; measuring that collapsed state again returns the same outcome.

# Quantum Simulator

## Project Overview

This quantum simulator is being developed to expand my understanding of quantum computing. My interest in this field developed rather suddenly during my time in college, but I've become fascinated by its potential applications in medicine, engineering, mathematics, and scientific research, as well as the ways it could influence future technologies. This growing interest motivated me to begin working on this project.

Through this project, I hope to strengthen my knowledge of quantum computing and improve my programming and mathematical skills. I also hope to collaborate with more experienced individuals, learn from their expertise, and explore new ideas. Ultimately, my goal is to develop the foundation necessary to conduct independent research and potentially contribute to future developments in quantum computing.

Currently, this simulator uses Python and NumPy to represent and manipulate single-qubit quantum states. It supports the application of Pauli-X and Hadamard gates, verifies state normalization and gate unitarity, and simulates quantum measurements and state collapse in the computational basis.

I've also developed tests in main.py and experiments in the experiments/ directory to examine the simulator's behavior. These experiments explore superposition, quantum interference, and the relationship between theoretical measurement probabilities and observed outcomes.

## Installation and Usage

This quantum simulator was developed using Python, with NumPy being used for mathematical calculations and Matplotlib for displaying experimental results. To run the simulator, Python must first be installed on your computer, alongside the required libraries.

### Installation

To begin, clone the GitHub repository onto your computer using the following command:

```bash
git clone https://github.com/cocv22/python_projects.git
```

Once the repository has been cloned, navigate to the quantum simulator directory:

```bash
cd python_projects/quant_simulator
```

The required Python libraries are listed in `requirements.txt`. They can be installed using:

```bash
python -m pip install -r requirements.txt
```

### Running the Simulator

Once the required libraries have been installed, the simulator can be executed through `main.py`:

```bash
python main.py
```

This file contains tests that verify the simulator's measurement behavior, including state collapse, normalization validation, and handling invalid inputs.

Additional automated tests can be executed using:

```bash
python test_circuits.py
```

These tests verify the creation of Bell states, the effect of gate order, and the handling of incompatible matrix dimensions.

### Running the Experiments

The `experiments/` directory contains five experiments developed throughout the project. Each experiment focuses on a different concept in quantum computing, including superposition, interference, measurement, entanglement, and quantum coherence.

The experiments can be executed individually from the `quant_simulator` directory. For example, Experiment 5 can be run using:

```bash
python -m experiments.exp05_coherence
```

The same format can be used for the other experiments by replacing the experiment name with the corresponding file name.

Some experiments require the user to enter a sample size, while others display graphs through Matplotlib to compare theoretical probabilities against experimental results.

Through these experiments, users can observe how quantum states are represented, transformed, and measured, as well as how their mathematical properties influence the results.

## Features

### Quantum States

Qubit states are represented as normalized two-element complex vectors, with each element describing the amplitude of a computational-basis state. The simulator checks normalization by summing the squared magnitudes of the amplitudes, which correspond to the probabilities of observing each basis state.

### Quantum Gates

The simulator applies the Pauli-X and Hadamard gates as matrix operations on a qubit state. Before applying a gate, it verifies that the state is normalized and the gate is unitary, helping ensure the operation preserves valid quantum-state behavior.

### Quantum Measurement and State Collapse

Measurement samples either computational-basis outcome according to the squared magnitudes of the state's amplitudes. Collapse can be enabled to replace the original state with the basis state matching the measured result; measuring that collapsed state again returns the same outcome.

## Experiments

### Experiment 01-Superposition

For the first experiment we tested out and simulated the superposition of a state, as well as what changes when applying a gate to said state. I worked on the zero state and applied an X and H gate. I initially predicted that applying an X gate would flip it into a one state, whilst applying the H gate would make it a plus state. In which case I was proven right once the results were displayed when using matplotlib.

### Experiment 02-Interference

In this experiment I seek to understand quantum interference. Both constructive and destructive interference. I started with initiating a plus and a minus state and then applied an H gate for both states. The plus state became a zero state and the minus state became a one state. Here I begin to better understand quantum interference. Since, the plus state had destructive interference onto the amplitude of one, and constructive interference on the amplitude of zero. When the minus state went through the same procedure, desctructive and constructive interference were seen on the minus state, simply in opposing order related to the plus state. The minus and plus state change into different states despite having an equal probability due to relative phase. It essentially directed what amplitudes to destruct and which to construct. As shown, it was different per state.

In the experiment we record the changes in probability, as well as the amplitudes of the altered states. Although, it shows that applying gates can change probability. I was able to better learn of interference, and how it's core principles can be applied to vectors to alter the amplitudes of quantum states in hopes to enhancing the probability of a specific result. An example would be how applying the H gate to a state changed the state itself, which would include it's amplitudes.

### Experiment 03-measurements

In this experiment I tested how the relative frequency of a quantum state changed or was altered with the size of a sample. This was done to understand how the frequency of one or zero drifted away from it's theoretical probability according ot the Law of Large Numbers, or if it followed the Law of Large Numbers. The experiment was run on a plus state which has a probability of 50% for a one and a zero. We then measured sample sizes that are selected by a user, for three total sample sizes. For each sample, we call the plus state and measure it giving out either a one or zero. We then get the frequency of zero's to then display it in a matplotlib graph, comparing it to the theoretical probability. Following this, the frequency of a zero or a one should approach it's theoretical probability the larger the sample gets. However, this isn't guaranteed, as a small sample may turn out to be more accurate than a very large sample.

Upon running the experiment, the graph shown through matplotlib showed an accurate description of the frequency of each state as the sample size increased. It was first ran a foxed amout of samples and frequencies. It was then changed to take in a certain number of samples, in this case three, then use that amount to ask the user for sizes to each sample to run the calculations and display them in a graph. The matplotlib graph showed the three distinct samples as well as the frequency of each, and how each differed from the theoretical probability as the sample sizes increased. I saw that although not always, the larger samples seem to approach the theoretical probability although it wasn't the case per every time the program ran.

### Experiment 04-entanglement

In this experiment I made an attempt at understanding quantum entanglement, as well as understanding how to differentiate it from a separable state. We started by making a bell_state with an operation gate from the tensor product of H and I and the combined state |00>. It was then finalized by applying a CNOT gate through matrix multipplication. These are the steps to making a bell state from a combined state, use a tensor product of H and I to create a superposition in the first qubit. Then use a CNOT to move the amplitudes in the system accordingly, making a bell/entangled state.

We can verify that it's an entangled state by using the condition \(\alpha\delta\ne\beta\gamma\) to check if it's entangled or not. If the two products are equal the it's separable, if not they they're entangled. This basically says that an entangled pure state cannot be expressed as a tensor of two individual single-qubit states.

Once the actual experiment runs, we see that we get roughly the |00> and |11> states with each having a 50 percent probability of being selected. The 50 percent is due to the amplitudes of the bell state. Upon measurement it's a 50 percent of either a |00> and |11>. In summary the probabilities are caused by getting the maginited of the amplitudes squared, otherwise known as the born rule.

One extra detail, as the experiment developed, I learned that coorelation doesn't guarantee that a state is entangled. Since a random mixture could produce the same probabilities as a bell state.

### Experiment 05-coherence

In this expirement I sought to better understand the coherence between an entangled bell state and how it differ from a classical mixture of two separable states. The experiment aimed at showing how a coherent state differs from a randomly selected state when a tensor product of a H gate is applied. I began by making a circuit function to apply tensor product gates more easily. Then I made a bell state and a h tensor gate. A new state was computed from the original bell state by applying the h tensor gate, and it turned out to be equal due to the h tensor gate applying constructive and destructive interference, keeping the state the same in general.

Another test was conducted for random mixture selection. Here the |00> and |11> states had a 50 percent chance of being selected each, once selected the h tensor was applied and the new state was measured. This was ran for a total of one thousand times to understand a rough estimate of the probabilites of the states, which would approach 25 percent to each possibility as the sample size increased. This is completely different from the bell state that remained the same all throughout. The general explaination for this is that the bell state's components form a coherent superposition. Whilst for a classical mixture, each preparation is treated separately, with it's measured probabilities aeraged.

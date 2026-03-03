import matplotlib.pyplot as plt
from qiskit import QuantumCircuit
from qiskit_aer import AerSimulator

def get_quantum_steps(n_steps):
    # Initialize the simulator
    simulator = AerSimulator()
    
    # Create a circuit with 1 qubit and 1 classical bit
    qc = QuantumCircuit(1, 1)
    qc.h(0)        # Put qubit in superposition (Real-randomness source)
    qc.measure(0, 0)
    
    steps = []
    for _ in range(n_steps):
        # Run the circuit for one "coin flip"
        job = simulator.run(qc, shots=1, memory=True)
        result = job.result().get_memory()[0]
        
        # Move +1 if '1', -1 if '0'
        steps.append(1 if result == '1' else -1)
    return steps

# Parameters
total_steps = 50
t_axis = list(range(total_steps + 1)) # t-axis
y_axis = [0]                          # Start y=0 at t=0

# Generate walk
random_moves = get_quantum_steps(total_steps)
for move in random_moves:
    y_axis.append(y_axis[-1] + move)

# Visualization
plt.figure(figsize=(10, 5))
plt.step(t_axis, y_axis, where='post', color='teal', label='Quantum Random Walk')
plt.axhline(0, color='black', linestyle='--', linewidth=0.8)
plt.title("2D Real-Random Walk (y-axis vs t-axis)")
plt.xlabel("Time (t)")
plt.ylabel("Position (y)")
plt.grid(True, alpha=0.3)
plt.legend()
plt.show()
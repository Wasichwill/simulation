import matplotlib.pyplot as plt
import numpy as np
from qiskit import QuantumCircuit
from qiskit_aer import AerSimulator

def get_quantum_angles(n_steps):
    sim = AerSimulator()
    # Using 9 qubits to get values up to 511 (covering 0-359 easily)
    num_qubits = 9
    qc = QuantumCircuit(num_qubits, num_qubits)
    qc.h(range(num_qubits)) 
    qc.measure(range(num_qubits), range(num_qubits))
    
    # Run batch to get all steps at once
    result = sim.run(qc, shots=n_steps, memory=True).result()
    memory = result.get_memory()
    
    angles = []
    for bitstring in memory:
        # Convert binary string to integer
        val = int(bitstring, 2)
        # Scale to 0-359 degrees 
        angle = (val / (2**num_qubits)) * 360
        angles.append(np.radians(angle)) # Convert to radians for math
    return angles

# Parameters
total_steps = 1000
step_length = 1.0
angles = get_quantum_angles(total_steps)

# Initialize space (y-axis and t-axis logic expanded)
x_pos = [0.0]
y_pos = [0.0]
t_axis = [0.0] # Z-axis

# Move randomly and record action in both 1D (angle) and 2D/3D space
for i, theta in enumerate(angles):
    # Calculate new x and y using trigonometry
    new_x = x_pos[-1] + step_length * np.cos(theta)
    new_y = y_pos[-1] + step_length * np.sin(theta)
    
    x_pos.append(new_x)
    y_pos.append(new_y)
    t_axis.append(i + 1)

# Visualization
fig = plt.figure(figsize=(10, 8))
ax = fig.add_subplot(111, projection='3d')

# Plot the space-time path
ax.plot(x_pos, y_pos, t_axis, lw=0.8, color='teal', alpha=0.8)

# Highlights
ax.scatter(0, 0, 0, color='red', s=50, label="Start (t=0)")
ax.scatter(x_pos[-1], y_pos[-1], t_axis[-1], color='black', s=30, label="End")

ax.set_xlabel('X (Space)')
ax.set_ylabel('Y (Space)')
ax.set_zlabel('T (Time)')
ax.set_title('Real-Random Walk: Continuous Angular Movement')
ax.legend()

plt.show()
import matplotlib.pyplot as plt
import numpy as np
from qiskit import QuantumCircuit
from qiskit_aer import AerSimulator

#  Generate real-random steps using Qiskit
def get_quantum_2d_steps(n_steps):
    sim = AerSimulator()
    qc = QuantumCircuit(2, 2)
    qc.h([0, 1]) 
    qc.measure([0, 1], [0, 1])
    
    result = sim.run(qc, shots=n_steps, memory=True).result()
    memory = result.get_memory()
    
    x_steps, y_steps = [], []
    for bitstring in memory:
        #  Move randomly +1 or -1 along axes
        if bitstring == '00':   # +x
            x_steps.append(1);  y_steps.append(0)
        elif bitstring == '01': # -x
            x_steps.append(-1); y_steps.append(0)
        elif bitstring == '10': # +y
            x_steps.append(0);  y_steps.append(1)
        else:                   # -y
            x_steps.append(0);  y_steps.append(-1)
    return x_steps, y_steps

# Parameters
total_steps = 500
x_moves, y_moves = get_quantum_2d_steps(total_steps)

#  Initialize space with t-axis (Time as Z)
x_pos = [0]
y_pos = [0]
t_axis = [0] #  This will be the z-axis

# Calculate 3D trajectory
for i in range(total_steps):
    x_pos.append(x_pos[-1] + x_moves[i])
    y_pos.append(y_pos[-1] + y_moves[i])
    t_axis.append(i + 1)

# Plotting in 3D
fig = plt.figure(figsize=(10, 8))
ax = fig.add_subplot(111, projection='3d')

# Plot the path
ax.plot(x_pos, y_pos, t_axis, lw=1, color='blue', alpha=0.7)

#  Start from origin at t=0
ax.scatter(0, 0, 0, color='red', s=50, label="Start (0,0,0)") 
ax.scatter(x_pos[-1], y_pos[-1], t_axis[-1], color='black', s=30, label="Current Position")

# Labels
ax.set_xlabel('X-axis')
ax.set_ylabel('Y-axis')
ax.set_zlabel('Time (t-axis)') # 
ax.set_title('3D Real-Random Walk: Time as Z-Axis')
ax.legend()

plt.show()
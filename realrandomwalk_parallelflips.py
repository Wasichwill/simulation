import matplotlib.pyplot as plt
from qiskit import QuantumCircuit
from qiskit_aer import AerSimulator

# "Real-random" results using Qiskit (Optimized)
def get_quantum_walk_data(n_steps):
    sim = AerSimulator()
    qc = QuantumCircuit(1, 1)
    qc.h(0) 
    qc.measure(0, 0)
    
    # Run all steps in one batch for speed
    result = sim.run(qc, shots=n_steps, memory=True).result()
    memory = result.get_memory() # List of '0's and '1's
    
    # Convert bits to actions (+1 or -1)
    actions_1d = [1 if bit == '1' else -1 for bit in memory]
    return actions_1d

# 2D space setup (y-axis and t-axis)
total_steps = 1000  # You can now do many more steps quickly
actions = get_quantum_walk_data(total_steps)

t_axis = [0] # Starting t=0 
y_axis = [0] # Starting y=0 

# Record the action in 2D space
current_y = 0
for step in actions:
    current_y += step
    y_axis.append(current_y)
    t_axis.append(len(t_axis))

# Visualization
plt.figure(figsize=(12, 6))
plt.plot(t_axis, y_axis, color='#007acc', linewidth=1)
plt.title(f"Optimized Real-Random Walk ({total_steps} steps)")
plt.xlabel("t-axis (Time)")
plt.ylabel("y-axis (Position)")
plt.axhline(0, color='black', lw=1, ls='--')
plt.grid(True, alpha=0.3)
plt.show()
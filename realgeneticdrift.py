import matplotlib.pyplot as plt
from qiskit import QuantumCircuit
from qiskit_aer import AerSimulator

def run_genetic_drift(limit=50):
    sim = AerSimulator()
    qc = QuantumCircuit(1, 1)
    qc.h(0)
    qc.measure(0, 0)
    
    # Initialize 2D space with y- and t-axis 
    y_axis = [0] # Start at y=0 
    t_axis = [0] # Start at t=0 
    
    # Run until fixation at absorbing walls
    while abs(y_axis[-1]) < limit:
        # Get "real-random" result from quantum simulator 
        result = sim.run(qc, shots=1, memory=True).result().get_memory()[0]
        
        # Move randomly +1 or -1 
        step = 1 if result == '1' else -1
        
        # Record action in both 1D and 2D space 
        y_axis.append(y_axis[-1] + step)
        t_axis.append(t_axis[-1] + 1)
        
        # Safety break for simulation
        if t_axis[-1] > 10000:
            break

    return t_axis, y_axis

# Execute simulation
t_data, y_data = run_genetic_drift(50)

# Visualization
plt.figure(figsize=(10, 5))
plt.plot(t_data, y_data, color='forestgreen', label='Allele Path')
plt.axhline(50, color='red', linestyle='--', label='Fixation (+50)')
plt.axhline(-50, color='red', linestyle='--', label='Extinction (-50)')
plt.axhline(0, color='black', linewidth=0.8)

plt.title("Quantum Genetic Drift Simulation: 1D Walk with Absorbing Walls")
plt.xlabel("Time / Generations (t-axis)")
plt.ylabel("Allele Frequency (y-axis)")
plt.legend()
plt.grid(True, alpha=0.3)
plt.show()

print(f"Simulation ended at t={t_data[-1]} due to hitting a boundary.")
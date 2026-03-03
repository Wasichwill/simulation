import matplotlib.pyplot as plt
import numpy as np
from qiskit import QuantumCircuit
from qiskit_aer import AerSimulator
from tqdm import tqdm

def run_quantum_genetic_drift_analysis(n_trials=100, limit=50):
    sim = AerSimulator()
    qc = QuantumCircuit(1, 1)
    qc.h(0) #  Superposition for real-randomness
    qc.measure(0, 0)
    
    all_walks = []
    fixation_times = []
    outcomes = []
    max_t = 0
    
    print(f"Starting {n_trials} quantum trials...")
    for _ in tqdm(range(n_trials), desc="Simulating"):
        y = 0 #  Start at y=0
        t = 0 #  Start at t=0
        walk = [0]
        
        while abs(y) < limit:
            #  Move randomly +1 or -1 based on quantum bit
            result = sim.run(qc, shots=1, memory=True).result().get_memory()[0]
            step = 1 if result == '1' else -1
            y += step
            
            #  Record the action in both 1D (step) and 2D (walk list)
            walk.append(y)
            t += 1
            if t > 20000: break # Safety exit
            
        all_walks.append(walk)
        fixation_times.append(t)
        outcomes.append(y)
        if len(walk) > max_t:
            max_t = len(walk)
            
    # Pad walks for averaging
    padded_walks = [w + [w[-1]] * (max_t - len(w)) for w in all_walks]
    avg_walk = np.mean(padded_walks, axis=0)
    
    return all_walks, avg_walk, fixation_times, outcomes

# Configuration
LIMIT = 50
TRIALS = 100
walks, average, times, final_positions = run_quantum_genetic_drift_analysis(TRIALS, LIMIT)

# Visualization: Two-panel figure
fig = plt.figure(figsize=(15, 10))

# Plot 1: Ensemble Trajectories
ax1 = plt.subplot2grid((2, 2), (0, 0), colspan=2)
for i, w in enumerate(walks):
    ax1.plot(range(len(w)), w, color='gray', linestyle='--', alpha=0.1, linewidth=0.8)
ax1.plot(range(len(average)), average, color='red', linewidth=2, label='Average Trajectory')
ax1.axhline(LIMIT, color='black', linewidth=1.5, label='Fixation Boundary (+50)')
ax1.axhline(-LIMIT, color='black', linewidth=1.5, label='Extinction Boundary (-50)')
ax1.set_title("1D Real-Random Walk Ensemble (Genetic Drift)")
ax1.set_xlabel("Time (t)")
ax1.set_ylabel("Position (y)")
ax1.legend(loc='upper right')

# Plot 2: Histogram of Fixation Times
ax2 = plt.subplot2grid((2, 2), (1, 0))
ax2.hist(times, bins=20, color='skyblue', edgecolor='black', alpha=0.7)
ax2.set_title("Distribution of Fixation Times")
ax2.set_xlabel("Time to Absorption (t)")
ax2.set_ylabel("Frequency")

# Plot 3: Outcomes (Fixation vs Extinction)
ax3 = plt.subplot2grid((2, 2), (1, 1))
fix_count = sum(1 for p in final_positions if p >= LIMIT)
ext_count = sum(1 for p in final_positions if p <= -LIMIT)
ax3.bar(['Fixation (+50)', 'Extinction (-50)'], [fix_count, ext_count], color=['green', 'salmon'])
ax3.set_title("Final Outcomes")
ax3.set_ylabel("Number of Trials")

plt.tight_layout()
plt.show()

print(f"Average Fixation Time: {np.mean(times):.2f} generations")
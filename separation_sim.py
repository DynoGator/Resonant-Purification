import numpy as np
import matplotlib.pyplot as plt

class IonicSeparationSim:
    """
    Simulates the trajectory of ions vs. water molecules 
    passing through a Quadrature-Locked Field.
    """
    def __init__(self, n_particles=100):
        self.n = n_particles
        # 0 = Water (Neutral), 1 = Sodium Ion (Charged)
        self.types = np.random.choice([0, 1], size=n_particles) 
        self.x = np.zeros(n_particles) # Position along pipe
        self.y = np.random.uniform(-1, 1, n_particles) # Vertical position
        self.coherence = 0.0 # Field Coherence (0 to 1)

    def run_step(self, coherence_level):
        self.coherence = coherence_level
        
        # Forward flow (same for everyone)
        self.x += 0.1
        
        # Field Effect (The Soliton Barrier)
        # Only acts on Type 1 (Ions)
        # Force pushes ions away from center (y=0) towards waste walls
        # Strength depends on Coherence
        field_strength = 0.05 * self.coherence
        
        # Apply force
        force = np.where(self.types == 1, np.sign(self.y) * field_strength, 0)
        
        # Add some Brownian noise
        noise = np.random.normal(0, 0.01, self.n)
        
        self.y += force + noise
        
        # Clamp to walls
        self.y = np.clip(self.y, -1.5, 1.5)

    def simulate(self):
        print(f"--- Simulating RIS at {int(self.coherence*100)}% Coherence ---")
        ion_pass_count = 0
        water_pass_count = 0
        
        for _ in range(50): # 50 time steps
            self.run_step(self.coherence)
            
        # Count who made it through the "Center Channel" (y between -0.5 and 0.5)
        # Ions should be pushed OUT of this zone.
        for i in range(self.n):
            in_center = -0.5 < self.y[i] < 0.5
            if in_center:
                if self.types[i] == 0: water_pass_count += 1
                if self.types[i] == 1: ion_pass_count += 1
                
        print(f"Water Molecules in Clean Stream: {water_pass_count}")
        print(f"Salt Ions Leaked into Clean Stream: {ion_pass_count}")
        efficiency = 100 * (1 - (ion_pass_count / max(1, np.sum(self.types == 1))))
        print(f"Calculated Rejection Efficiency: {efficiency:.1f}%")
        print("-" * 30)

if __name__ == "__main__":
    # 1. Run Control (Low Coherence)
    sim_low = IonicSeparationSim()
    sim_low.run_step(coherence_level=0.1) # Weak field
    sim_low.simulate()
    
    # 2. Run Treatment (High Coherence / Flow State)
    sim_high = IonicSeparationSim()
    sim_high.run_step(coherence_level=0.95) # Phase-Locked Soliton
    sim_high.simulate()

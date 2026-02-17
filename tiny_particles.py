import numpy as np
import random

print("Tiny Physics Particle Simulation (16-bit)\n")

# User inputs
num_particles = int(input("Number of particles: "))
timesteps = int(input("Number of timesteps: "))

# Box dimensions
box_width = np.float16(100.0)
box_height = np.float16(50.0)

# Positions: shape [num_particles, 2]
positions = np.zeros((num_particles, 2), dtype=np.float16)
velocities = np.zeros((num_particles, 2), dtype=np.float16)

# Random initial positions inside the box
for i in range(num_particles):
    positions[i][0] = np.float16(random.uniform(0, float(box_width)))   # x
    positions[i][1] = np.float16(random.uniform(0, float(box_height)))  # y
    # Random velocities between -1 and 1
    velocities[i][0] = np.float16(random.uniform(-1, 1))
    velocities[i][1] = np.float16(random.uniform(-1, 1))

# Main Physics Loop
for step in range(1, timesteps + 1):
    for i in range(num_particles):
        # Update position: New Position = Old Position + Velocity
        positions[i][0] = np.float16(positions[i][0] + velocities[i][0])
        positions[i][1] = np.float16(positions[i][1] + velocities[i][1])

        # Check collisions with X-walls (0 and box_width)
        if positions[i][0] <= 0:
            positions[i][0] = np.float16(0) # Snap to boundary
            velocities[i][0] = np.float16(-velocities[i][0]) # Reflect
        elif positions[i][0] >= box_width:
            positions[i][0] = box_width     # Snap to boundary
            velocities[i][0] = np.float16(-velocities[i][0]) # Reflect

        # Check collisions with Y-walls (0 and box_height)
        if positions[i][1] <= 0:
            positions[i][1] = np.float16(0)
            velocities[i][1] = np.float16(-velocities[i][1])
        elif positions[i][1] >= box_height:
            positions[i][1] = box_height
            velocities[i][1] = np.float16(-velocities[i][1])

    # Print results every 50 steps
    if step % 50 == 0:
        print(f"\nStep {step}: Sample particle positions:")
        for j in range(min(5, num_particles)):
            print(f"Particle {j+1}: x={positions[j][0]}, y={positions[j][1]}")
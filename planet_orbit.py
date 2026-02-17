from decimal import Decimal, getcontext

# Set precision to 128-bit floats (34 decimal digits)
getcontext().prec = 34

print("128-BIT SCIENTIFIC ORBITAL SIMULATION")

# User inputs
timesteps = int(input("Number of timesteps: "))
dt = Decimal(input("Timestep size (seconds): "))
num_planets = int(input("Number of planets (up to 8): "))

G = Decimal('6.67430e-11') # gravity
star_mass = Decimal('1.989e30') # mass of the sun
au = Decimal('1.496e11') # 1 earth-sun distance

positions = []
velocities = []

# use the square root of (G*M/r) to find the correct velocity for a stable orbit
for i in range(num_planets):
    # Spacing planets out: 0.4 AU, 0.7 AU, 1.0 AU, 1.5 AU, etc.
    dist_multiplier = Decimal('0.4') + (Decimal(i) * Decimal('0.5'))
    dist = au * dist_multiplier
    
    positions.append([dist, Decimal('0.0')])
    
    # calculate stable orbital velocity: v = sqrt(G * M / r)
    v_orbital = (G * star_mass / dist).sqrt()
    velocities.append([Decimal('0.0'), v_orbital])

# RUN SIMULATION
for step in range(1, timesteps + 1):
    for i in range(num_planets):
        # Vector from planet to star
        dx = -positions[i][0]
        dy = -positions[i][1]
        
        # DISTANCE CALCULATION
        dist_sq = dx**2 + dy**2
        distance = dist_sq.sqrt()

        # Gravitational acceleration
        force = G * star_mass / dist_sq
        ax = force * dx / distance
        ay = force * dy / distance

        # Update velocity
        velocities[i][0] += ax * dt
        velocities[i][1] += ay * dt

        # Update position
        positions[i][0] += velocities[i][0] * dt
        positions[i][1] += velocities[i][1] * dt

    # Print output every 50 steps
    if step % 50 == 0 or step == 1 or step == timesteps:
        print(f"\n--- STEP {step} ---")
        for j in range(num_planets):
            print(f"Planet {j+1}: x={positions[j][0]}, y={positions[j][1]}")
# %%
import time
import math
import numpy as np
import matplotlib.pyplot as plt
from datetime import datetime
from coppeliasim_zmqremoteapi_client import RemoteAPIClient

# %%
# 1. Setup Connection
client = RemoteAPIClient()
sim = client.require('sim')

# %%
# 2. Start Simulation
sim.startSimulation()
print("Simulation Started")

# %%
# 3. Simple Test: Post a message to CoppeliaSim status bar
sim.addLog(1, "Hello from Python!")

p3dx_RW = sim.getObject("/PioneerP3DX/rightMotor")
p3dx_LW = sim.getObject("/PioneerP3DX/leftMotor")

rw = 0.195/2
rb = 0.381/2
d = 0.05

# Data storage for temporal plot
time_data = []
wr_data = []
wl_data = []
vx_data = []
wx_data = []
# %%
try:
    # 4. Main Loop (Run for 10 seconds)
    start_time = time.time()
    while (time.time() - start_time) < 20:
        
        # --- STUDENT CODE GOES HERE ---
        # Example: Print elapsed time
        elapsed = time.time() - start_time
        print(f"Running... {elapsed:.1f}s", end="\r")
        
        time.sleep(0.1) 
        wr_vel = sim.getJointTargetVelocity(p3dx_RW)
        wl_vel = sim.getJointTargetVelocity(p3dx_LW)
        
        sim.addLog(1, f"RW:{wr_vel:.1f}rad/s, LW:{wl_vel:.1f}rad/s")
        
        vx = (wr_vel + wl_vel)*rw/rb
        wx = (wr_vel - wl_vel)*rw/rb
        
        sim.addLog(1, f"Vx:{vx:.1f}m/s, WX:{wx:.1f}rad/s")
        
        # Save data for plotting
        time_data.append(elapsed)
        wr_data.append(wr_vel)
        wl_data.append(wl_vel)
        vx_data.append(vx)
        wx_data.append(wx)
    
        
    

finally:
    # 5. Stop Simulation safely
    sim.stopSimulation()
    print("\nSimulation Stopped")
    
    # Temporal Plot
plt.figure()

# Joint velocity plot
plt.subplot(2,1,1)
plt.plot(time_data, wr_data, label='Right Wheel Velocity')
plt.plot(time_data, wl_data, label='Left Wheel Velocity')
plt.title('Joint Velocity vs Time')
plt.xlabel('Time (s)')
plt.ylabel('Angular Velocity (rad/s)')
plt.legend()
plt.grid()

# Body velocity plot
plt.subplot(2,1,2)
plt.plot(time_data, vx_data, label='Linear Velocity Vx')
plt.plot(time_data, wx_data, label='Angular Velocity Wx')
plt.title('Body Velocity vs Time')
plt.xlabel('Time (s)')
plt.ylabel('Velocity (m/s & rad/s)')
plt.legend()
plt.grid()

plt.tight_layout()
plt.show()
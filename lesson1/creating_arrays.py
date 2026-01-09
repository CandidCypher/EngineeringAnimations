"""
creating_arrays.py

Author: Cameron Owens <cameronallanowens@gmail.com>
License: MIT
Copyright (c) 2026 Cameron Owens
"""


import matplotlib.pyplot as plt
import matplotlib.gridspec as gridspec
import matplotlib.animation as animation
import numpy as np

# Setup linespace for time
# This is because we are plotting only a specific
# window of time.
t0 = 0 #[hrs]
t_end = 2.0 #[hrs]
dt = 0.005 #[hrs] == 18 seconds

# X Array Information (first the array of time)
# (start, end 'but not including', timestep)
# Time Axis
t = np.arange(t0, t_end+dt, dt)

# X Position on time array
x = 800 * t # Defines datapoints for x dir over time

# Create the y axis array
altitude = 2
y = np.ones(len(t))*2 # <- generate 401 elements with val of 2

# Velocity
x_velocity = np.ones(len(t))*800

#### ANIMATION #####
num_frames = len(t)

def update_plot(num):
    plane_trajectory.set_data(x[0:num], y[0:num])
    return plane_trajectory,

fig = plt.figure(figsize=(16,9), dpi=120, facecolor=(0.8, 0.8, 0.8))
gs = gridspec.GridSpec(2,2) # creates an array for subplots

# Subplot 1 (Plane Along Trajecctory)
ax0 = fig.add_subplot(gs[0,:], facecolor=(0.8,0.8,0.8))
plane_trajectory = ax0.plot([], [], 'g', linewidth=2)[0]


plane_animation = animation.FuncAnimation(fig,
                                          update_plot,
                                          frames=num_frames,
                                          interval=20,
                                          repeat=True,
                                          blit=True)
plt.xlim(x[0], x[-1])
plt.ylim(0, 3)
plt.show()
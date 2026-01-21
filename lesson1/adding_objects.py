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

# Sine wave data
amplitude = 1.5
frequency = t_end*2  # cycles per time unit
sine_wave = amplitude * np.sin(2 * np.pi * frequency * t)

# 3rd Function Data (use t+0.01 to avoid log(0) = -inf)
log_data = np.log(t + 0.01)

# Circle data (parametric: x = r*cos(θ), y = r*sin(θ))
radius = 2
theta = np.linspace(0, 2 * np.pi, len(t))
circle_x = radius * np.cos(theta)
circle_y = radius * np.sin(theta)

#### ANIMATION #####
num_frames = len(t)

def update_plot(num):
    plane_trajectory.set_data(x[0:num], y[0:num])
    sine_trajectory.set_data(t[0:num], sine_wave[0:num])
    log_trajectory.set_data(t[0:num], log_data[0:num])
    circle_trajectory.set_data(circle_x[0:num], circle_y[0:num])
    return plane_trajectory, sine_trajectory, log_trajectory, circle_trajectory,

fig = plt.figure(figsize=(16,9), dpi=120, facecolor=(0.8, 0.8, 0.8))
gs = gridspec.GridSpec(2,2) # creates an array for subplots
gs2 = gridspec.GridSpec(4,3) # What if we wanted to divide this differently?

# Subplot 1 (Plane Along Trajecctory)
#object_name = fig.add_subplot(placement, facecolor=(r, g, b))
ax0 = fig.add_subplot(gs2[0,:], facecolor=(1,1,1))
ax0.set_xlim(x[0], x[-1])
ax0.set_ylim(0, 3)

ax1 = fig.add_subplot(gs2[1,:], facecolor=(1,1,1))
ax1.set_xlim(t[0], t[-1])
ax1.set_ylim(-amplitude - 0.5, amplitude + 0.5)



ax2 = fig.add_subplot(gs2[2,:], facecolor=(1, 1, 1))
ax2.set_xlim(t[0], t[-1])
ax2.set_ylim(log_data[0], log_data[-1])

ax3 = fig.add_subplot(gs2[3,:], facecolor=(1, 1, 1))
ax3.set_xlim(-radius - 0.5, radius + 0.5)
ax3.set_ylim(-radius - 0.5, radius + 0.5)
ax3.set_aspect('equal')  # Ensures circle looks round

plane_trajectory = ax0.plot([], [], 'g', linewidth=2)[0]
sine_trajectory = ax1.plot([], [], 'b', linewidth=2)[0]
log_trajectory = ax2.plot([], [], 'r', linewidth=1)[0]
circle_trajectory = ax3.plot([], [], 'm', linewidth=2)[0]

plane_animation = animation.FuncAnimation(fig,
                                          update_plot,
                                          frames=num_frames,
                                          interval=20,
                                          repeat=True,
                                          blit=True)

plt.show()
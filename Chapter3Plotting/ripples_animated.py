import numpy as np
import matplotlib.pyplot as plt
import matplotlib.animation as animation
from matplotlib.widgets import Slider

# Initial parameters
separation=30.0
side=100.0
points=300
delta_t=0.1

speed0=5.0
wavelength0=5.0
xi0=1.0

# Grid
x = np.linspace(0, side, points)
y = np.linspace(0, side, points)
X, Y = np.meshgrid(x, y)

# Positions of ripple origin
x1, y1 = side/2 + separation/2, side/2
x2, y2 = side/2 - separation/2, side/2

# Distances
r1 = np.sqrt((X - x1)**2 + (Y - y1)**2)
r2 = np.sqrt((X - x2)**2 + (Y - y2)**2)

# Mutable parameters (sliders)
wavelength=wavelength0
speed=speed0

# Wave parameters computation
def update_wave_params():
    global k,omega
    k = 2*np.pi/wavelength
    period = wavelength/speed
    omega = 2*np.pi/period

update_wave_params()

# Figure
fig, ax = plt.subplots()
plt.subplots_adjust(left=0.1,bottom=0.35)

im = ax.imshow(
    np.zeros((points, points)),
    origin='lower',
    extent=[0, side, 0, side],
    cmap='gray',
    vmin=-2*xi0,
    vmax=2*xi0
)

ax.set_xlabel("x (cm)")
ax.set_ylabel("y (cm)")

# Sliders

ax_wavelength = plt.axes([0.25, 0.15, 0.5, 0.03])
ax_speed      = plt.axes([0.25, 0.10, 0.5, 0.03])
ax_wavelength_ratio = plt.axes([0.25,0.05,0.5,0.03])

slider_wavelength = Slider(ax_wavelength, "Wavelength", 1.0, 20.0, valinit=wavelength0)
slider_speed      = Slider(ax_speed,      "Speed",      1.0, 20.0, valinit=speed0)
slider_wavelength_ratio = Slider(ax_wavelength_ratio, "Wavelegth ratio\n(right source/left source)", 0.0, 10.0, valinit=1.0)

def update_wavelength(val):
    global wavelength
    wavelength = val
    update_wave_params()

def update_speed(val):
    global speed
    speed = val
    update_wave_params()

def update_wavelength_ratio(val):
    global n
    n=val

update_wavelength_ratio(1)

slider_wavelength.on_changed(update_wavelength)
slider_speed.on_changed(update_speed)
slider_wavelength_ratio.on_changed(update_wavelength_ratio)

# Animation function
def animate(frame):
    t = frame * delta_t
    xi = xi0 * (np.sin(n*k*r1 - omega*t) + np.sin(k*r2 - omega*t))
    im.set_array(xi)
    return [im]

ani = animation.FuncAnimation(
    fig,
    animate,
    interval=50,
    blit=True
)

plt.show()

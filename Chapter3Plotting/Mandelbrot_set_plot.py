#From comp phys page 122
import matplotlib.pyplot as plt
import numpy as np
import math
from matplotlib.colors import LogNorm

N = 600
no_iter = 200

x = np.linspace(-2, 2, N)
y = np.linspace(-2, 2, N)
X, Y = np.meshgrid(x, y)

Z = np.zeros_like(X, dtype=complex)
C = X + 1j*Y

mask = np.ones_like(X, dtype=bool)
escape_time = np.ones_like(X, dtype=int)

for _ in range(no_iter):
    Z[mask] = Z[mask]**2 + C[mask]
    mask[np.abs(Z) > 2] = False
    escape_time[mask]+=1

fig,ax =plt.subplots()
im = plt.imshow(escape_time, origin='lower', extent=[-2,2,-2,2], cmap='jet', norm=LogNorm())
plt.colorbar(im, label="Escape Time")
plt.show()


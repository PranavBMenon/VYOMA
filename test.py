import numpy as np
import matplotlib.pyplot as plt

jezero=np.load("data/Processed/jezero_elevation.npy")
plt.figure(figsize=(10, 5))

plt.hist(jezero.flatten(), bins=100)

plt.xlabel("Elevation (m)")
plt.ylabel("Number of pixels")
plt.title("Jezero Elevation Distribution")

plt.grid()
plt.show()
import numpy as np
import matplotlib.pyplot as plt

file_path="data/elevation/megt90n000gb.img"
elevation=np.fromfile(file_path,dtype=">i2")
elevation=elevation.reshape((5760, 11520))
plt.figure(figsize=(14,7))
plt.imshow(elevation,cmap="terrain",interpolation="nearest")
plt.show()
print(elevation)
print(elevation.shape)
print(elevation.min(),elevation.max())


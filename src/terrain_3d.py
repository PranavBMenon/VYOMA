import numpy as np
import matplotlib.pyplot as plt

elevation=np.load("data/Processed/jezero_elevation.npy")
resolution=926.11533434
rows,cols=elevation.shape
x=np.arange(cols)*resolution
y=np.arange(rows)*resolution
X,Y=np.meshgrid(x,y)
Z=elevation.astype(float)
fig=plt.figure(figsize=(12,9))
ax=fig.add_subplot(111,projection="3d")
ax.plot_surface(X,Y,Z,cmap="terrain",linewidth=0,antialiased=True)
plt.hist(elevation.flatten(), bins=100)
print("Centre elevation:", elevation[70, 80])
print("Standard deviation:", elevation.std())
print("1st percentile:", np.percentile(elevation, 1))
print("99th percentile:", np.percentile(elevation, 99))
plt.grid()
plt.show()
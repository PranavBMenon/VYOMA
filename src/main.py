import numpy as np
import matplotlib.pyplot as plt

file_path="data/elevation/megt90n000gb.img"
elevation=np.fromfile(file_path,dtype=">i2")
elevation=elevation.reshape((5760, 11520))
north=19.5
south=17.5
west=76.5
east=79.0
top=int((90-north)*64)
bottom=int((90-south)*64)
left=int(west*64)
right=int(east*64)
jezero = elevation[top:bottom,left:right]
np.save("data/Processed/jezero_elevation.npy",jezero)
plt.figure(figsize=(10,8))
plt.imshow(jezero,cmap="terrain",extent=[west,east,south,north],interpolation="nearest",origin="upper")

plt.show()
print(elevation)
print(elevation.shape)
print(elevation.min(),elevation.max())


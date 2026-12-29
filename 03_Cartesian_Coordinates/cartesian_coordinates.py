import numpy as np

# Let's create a simple Python program that represents
# a point in three-dimensional Cartesian space
# and calculates the distance between two points.

# Define two points in the 3D cartesian coordinates

P1 = np.array([2,3,4])
P2 = np.array([7,3,4])

# calculate the displacement b/w P1 and P2

displacement = P2 - P1

# calculate distance by finding the magnitude of the displacement
# vector. For this we use norm(vector magnitude)
# linalg = Linear Algebra

distance = np.linalg.norm(displacement)

# Display results
print("First Point:", P1)
print("Second Point:", P2)

print("Displacement:", displacement)
print("Distance:", distance, "meters")

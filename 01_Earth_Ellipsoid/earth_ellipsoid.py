
import numpy as np
import matplotlib.pyplot as plt

# WGS84 Earth reference ellipsoid
a = 6378137.0          # Equatorial radius (metres)
f = 1 / 298.257223563  # Flattening

b = a * (1 - f)        # Polar radius (metres)

print("EARTH ELLIPSOID MODEL")
print("---------------------")
print(f"Equatorial radius: {a / 1000:.3f} km")
print(f"Polar radius:      {b / 1000:.3f} km")
print(f"Flattening:        {f:.10f}")

# Generate latitude and longitude
latitude = np.linspace(-np.pi / 2, np.pi / 2, 100)
longitude = np.linspace(0, 2 * np.pi, 150)

lon, lat = np.meshgrid(longitude, latitude)

# Convert ellipsoid coordinates into Cartesian coordinates
x = a * np.cos(lat) * np.cos(lon)
y = a * np.cos(lat) * np.sin(lon)
z = b * np.sin(lat)

# Convert metres to kilometres
x = x / 1000
y = y / 1000
z = z / 1000

# Create 3D visualization
fig = plt.figure(figsize=(10, 8))
ax = fig.add_subplot(111, projection="3d")

ax.plot_surface(
    x, y, z,
    cmap="ocean",
    edgecolor="none",
    alpha=0.95
)

ax.set_title("WGS84 Earth Reference Ellipsoid")
ax.set_xlabel("X (km)")
ax.set_ylabel("Y (km)")
ax.set_zlabel("Z (km)")

ax.set_box_aspect((1, 1, b / a))

plt.tight_layout()
plt.show()
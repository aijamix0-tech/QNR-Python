
import numpy as np
import matplotlib.pyplot as plt

# 1. WGS84 Earth parameters (metres)
a = 6378137.0
b = 6356752.3142

# 2. Calculate eccentricity squared
e2 = (a**2 - b**2) / a**2

# 3. Convert geodetic latitude/longitude
# into ECEF coordinates

def geodetic_to_ecef(lat, lon):

    lat = np.radians(lat)
    lon = np.radians(lon)

    N = a / np.sqrt(1 - e2 * np.sin(lat)**2)

    X = N * np.cos(lat) * np.cos(lon)
    Y = N * np.cos(lat) * np.sin(lon)
    Z = N * (1 - e2) * np.sin(lat)

    return X, Y, Z

# 4. Create ellipsoid surface
latitudes = np.linspace(-90, 90, 100)
longitudes = np.linspace(-180, 180, 100)

LAT, LON = np.meshgrid(latitudes, longitudes)

X, Y, Z = geodetic_to_ecef(LAT, LON)

# 5. Create 3D figure
fig = plt.figure(figsize=(12, 10))
ax = fig.add_subplot(111, projection='3d')

# 6. Draw Earth surface
ax.plot_surface(
    X, Y, Z,
    cmap='Blues',
    alpha=0.65,
    edgecolor='none'
)

# 7. Draw latitude lines
for lat in range(-80, 90, 20):

    lon = np.linspace(-180, 180, 200)

    x, y, z = geodetic_to_ecef(
        np.full_like(lon, lat),
        lon
    )

    ax.plot(x, y, z, color='red', linewidth=0.8)


# 8. Draw longitude lines
for lon in range(-180, 180, 30):

    lat = np.linspace(-90, 90, 200)

    x, y, z = geodetic_to_ecef(
        lat,
        np.full_like(lat, lon)
    )

    ax.plot(x, y, z, color='green', linewidth=0.8)


# 9. Draw equator
lon = np.linspace(-180, 180, 300)

x, y, z = geodetic_to_ecef(
    np.zeros_like(lon), lon
)

ax.plot(x, y, z, color='yellow', linewidth=2.5,
        label='Equator (0°)')


# 10. Mark North and South poles
ax.scatter([0, 0], [0, 0], [b, -b],
           color='black', s=40, label='Poles')

# 11. Labels and title
ax.set_xlabel('X (metres)')
ax.set_ylabel('Y (metres)')
ax.set_zlabel('Z (metres)')

ax.set_title('WGS84 Earth: Latitude and Longitude Grid')

ax.set_box_aspect((a, a, b))
ax.legend()

plt.show()


import numpy as np

# WGS84 constants
a = 6378137.0
b = 6356752.314245

# First eccentricity squared
e2 = (a**2 - b**2) / a**2


def ecef_to_geodetic(X, Y, Z):

    # Calculate longitude
    longitude = np.arctan2(Y, X)

    # Horizontal distance from Z-axis
    p = np.sqrt(X**2 + Y**2)

    # Initial latitude estimate
    latitude = np.arctan2(
        Z,
        p * (1 - e2)
    )

    # Iterative latitude calculation
    for i in range(10):

        N = a / np.sqrt(
            1 - e2 * np.sin(latitude)**2
        )

        latitude_new = np.arctan2(
            Z + e2 * N * np.sin(latitude),
            p
        )

        latitude = latitude_new

    # Calculate final N
    N = a / np.sqrt(
        1 - e2 * np.sin(latitude)**2
    )

    # Calculate altitude
    if abs(np.cos(latitude)) > 1e-10:
        altitude = p / np.cos(latitude) - N
    else:
        altitude = abs(Z) - b

    # Convert radians to degrees
    latitude = np.degrees(latitude)
    longitude = np.degrees(longitude)

    return latitude, longitude, altitude


# Test using our previous ECEF coordinates
X = 1472987.171579897
Y = 5240318.756897141
Z = 3313391.5172733087

latitude, longitude, altitude = ecef_to_geodetic(X, Y, Z)

print("Geodetic Coordinates:")
print("Latitude =", latitude, "degrees")
print("Longitude =", longitude, "degrees")
print("Altitude =", altitude, "meters")

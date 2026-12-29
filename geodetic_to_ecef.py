import numpy as np

# Define WGS84 Constants

a = 6378137.0
b = 6356752.314245

e2 = (a**2 - b**2) / a**2

# Create the conversion function from geodetic to ECEF

def geodetic_to_ecef(latitude, longitude, altitude):

    # Convert degrees into radians

    lat = np.radians(latitude)
    lon = np.radians(longitude)

    # Calclate the Prime Vertical radius of Curvature

    N = a / np.sqrt(1 - e2 * np.sin(lat)**2)

    # calculate ECEF Coordinates

    X = (N + altitude) * np.cos(lat) * np.cos(lon)

    Y = (N + altitude) * np.cos(lat) * np.sin(lon)

    Z = (N * (1 - e2) + altitude) * np.sin(lat)

    return X, Y, Z

### Test the Function

latitude = 31.5
longitude = 74.3
altitude = 200

X, Y, Z = geodetic_to_ecef(
    latitude,
    longitude,
    altitude
)

print("ECEF Coordinates:")
print("X =", X, "meters")
print("Y =", Y, "meters")
print("Z =", Z, "meters")
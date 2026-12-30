# Earth Ellipsoid Model – WGS84

## 1. Overview

This project implements a three-dimensional mathematical model of Earth using the **WGS84 (World Geodetic System 1984) reference ellipsoid**.

Unlike a perfect sphere, Earth is slightly flattened at the poles and bulges at the equator. Therefore, a mathematical ellipsoid provides a more accurate representation of Earth's shape for geodesy, geographic information systems (GIS), satellite positioning, and navigation applications.

This Python program calculates the fundamental geometric parameters of the WGS84 reference ellipsoid and generates a three-dimensional visualization of Earth's shape using NumPy and Matplotlib.

This module is part of the **Quantum Navigation Research (QNR) Project**, which aims to develop a foundation for investigating navigation technologies that can operate independently of conventional GPS systems.

## 2. Objectives

The main objectives of this module are:

- Understand Earth's shape as an oblate spheroid.
- Implement the WGS84 reference ellipsoid mathematically.
- Calculate Earth's equatorial and polar radii.
- Understand the relationship between flattening and Earth's geometry.
- Convert ellipsoidal latitude and longitude into three-dimensional Cartesian coordinates.
- Generate a 3D visualization of the Earth reference ellipsoid using Python.

## 3. Mathematical Background

### 3.1 Earth's Shape

Earth is approximately an oblate spheroid (oblate ellipsoid).

An oblate spheroid has:
- A larger radius at the equator.
- A smaller radius at the poles.
- Rotational symmetry around its polar axis.

The WGS84 reference ellipsoid represents this geometry using two principal parameters:

**Semi-major axis (a):**

The equatorial radius of Earth.

a = 6,378,137.0 metres

**Flattening (f):**

A dimensionless parameter describing how much Earth is flattened at the poles.

f = 1 / 298.257223563

### 3.2 Calculation of the Polar Radius

The polar radius, also called the semi-minor axis (b), is calculated using:

b = a(1 - f)

Where:

- a = Equatorial radius
- b = Polar radius
- f = Flattening

For the WGS84 ellipsoid:

b ≈ 6,356,752.314 metres

### 3.3 Ellipsoid Equation

The three-dimensional mathematical equation of an oblate spheroid is:

(x² / a²) + (y² / a²) + (z² / b²) = 1

Where:

- x = Cartesian coordinate along the X-axis.
- y = Cartesian coordinate along the Y-axis.
- z = Cartesian coordinate along the Z-axis.
- a = Equatorial semi-major axis.
- b = Polar semi-minor axis.

This equation describes the idealized reference surface used in this program.

## 4. Coordinate Transformation

The program generates latitude and longitude values and converts them into three-dimensional Cartesian coordinates.

The transformation equations are:

x = a cos(φ) cos(λ)

y = a cos(φ) sin(λ)

z = b sin(φ)

Where:

- φ (phi) = Geodetic latitude in radians.
- λ (lambda) = Longitude in radians.
- a = Equatorial radius.
- b = Polar radius.

The resulting X, Y, and Z coordinates describe points on the WGS84 reference ellipsoid.

**Note:** These equations parameterize the ellipsoid using latitude and longitude. For an oblate ellipsoid, the latitude parameter φ in these particular equations is the parametric (reduced) latitude, not geodetic latitude. A full geodetic-to-ECEF transformation is covered in a separate module.


## 5. Expected Numerical Output

The program displays the following Earth ellipsoid parameters:

```text
EARTH ELLIPSOID MODEL
---------------------
Equatorial radius: 6378.137 km
Polar radius:      6356.752 km
Flattening:        0.0033528107
```

A 3D graphical representation of the WGS84 Earth reference ellipsoid is also generated.


## 6. Scientific Significance in Quantum Navigation Research

Understanding Earth's reference geometry is an essential first step in developing advanced navigation systems.

The WGS84 ellipsoid provides a mathematical reference for:

1. Geographic positioning.
2. Geodetic coordinate transformations.
3. Earth-Centred, Earth-Fixed (ECEF) coordinate calculations.
4. Satellite navigation systems.
5. Inertial navigation and sensor-based positioning.
6. Future investigations into GPS-independent and quantum-assisted navigation.

This module establishes the geometric foundation for subsequent QNR project modules.

## 7. Future Development

Planned developments in this project include:

- Geographic latitude and longitude calculations.
- Geodetic coordinate systems.
- Cartesian coordinate systems.
- ECEF coordinate transformations.
- Altitude calculations above the reference ellipsoid.
- Integration of inertial measurement unit (IMU) sensor data.
- Investigation of quantum sensing technologies for GPS-independent navigation.

## 8. Project

**Project:** Quantum Navigation Research (QNR)

**Programming Language:** Python

**Research Focus:** Earth geometry, geospatial coordinate systems, navigation technologies, and quantum-assisted navigation.

---

*This module is an educational and research-oriented implementation of the WGS84 Earth reference ellipsoid, developed as part of the foundation of the QNR project.*
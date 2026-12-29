# 🌍 WGS84 Earth Latitude and Longitude Modelling Using Python

**Research Initiative:** Quantum Navigation Research (QNR)  
**Project Area:** Computational Physics | Geodesy | Navigation Systems

## 1. Project Overview

This project presents a Python-based three-dimensional computational model of Earth's reference ellipsoid using the World Geodetic System 1984 (WGS84).

The program converts geodetic latitude and longitude coordinates into Earth-Centred, Earth-Fixed (ECEF) Cartesian coordinates.

It also generates a three-dimensional visualization of Earth's ellipsoidal surface, including latitude lines, longitude lines, the equator, and geographic poles.

The implementation provides a computational foundation for understanding geodetic reference systems and coordinate transformations used in navigation and geospatial applications.

## 2. Scientific Background

Earth is not a perfect sphere. Its approximate shape is represented mathematically by an oblate ellipsoid.

The WGS84 reference ellipsoid is defined by two principal parameters:

- Semi-major axis (a): 6,378,137.0 metres
- Semi-minor axis (b): 6,356,752.3142 metres

The first eccentricity squared is calculated as:

e² = (a² − b²) / a²

This parameter describes the ellipsoid's departure from a spherical shape.

## 3. Mathematical Model

### 3.1 Prime Vertical Radius of Curvature

The prime vertical radius of curvature is:

N(φ) = a / √(1 − e² sin²φ)

Where:

- φ represents geodetic latitude.
- a represents the semi-major axis.
- e² represents first eccentricity squared.

### 3.2 Geodetic to ECEF Transformation

For points on the reference ellipsoid (zero ellipsoidal height):

X = N cosφ cosλ

Y = N cosφ sinλ

Z = N(1 − e²) sinφ

Where:

- φ = Geodetic latitude
- λ = Longitude
- X, Y, Z = Earth-fixed Cartesian coordinates

## 4. Computational Algorithm

1. Define WGS84 semi-major and semi-minor axes.
2. Calculate first eccentricity squared.
3. Convert latitude and longitude from degrees to radians.
4. Calculate the prime vertical radius of curvature.
5. Transform geodetic coordinates into ECEF coordinates.
6. Generate latitude and longitude arrays.
7. Create the ellipsoidal Earth surface.
8. Plot latitude and longitude grid lines.
9. Draw the equator.
10. Mark the North and South poles.
11. Generate the three-dimensional visualization.

## 5. Technologies and Libraries

- Python
- NumPy — Numerical calculations and coordinate arrays.
- Matplotlib — Three-dimensional scientific visualization.

## 6. Installation and Execution

Install the required libraries:

```bash
pip install numpy matplotlib
```

Run the program:

```bash
python earth_latitude_longitude.py
```

## 7. Program Output

The program generates a three-dimensional visualization containing:

- WGS84 Earth reference ellipsoid.
- Latitude grid lines.
- Longitude grid lines.
- Equatorial reference line.
- North and South geographic poles.
- Earth-fixed X, Y, and Z coordinate axes.

## 8. Applications and Research Relevance

Understanding Earth's reference geometry and coordinate transformations is important in:

- Geodesy and geospatial science.
- Geographic Information Systems (GIS).
- Satellite navigation.
- Inertial navigation.
- Scientific coordinate modelling.
- GPS-independent navigation research.

This implementation represents an initial computational step in the broader Quantum Navigation Research (QNR) initiative.

## 9. Current Model Limitations

The current implementation calculates coordinates on the WGS84 reference ellipsoid and assumes zero ellipsoidal height.

It does not yet implement altitude-dependent positioning, coordinate inverse transformations, or a complete navigation solution.

These are potential areas for future development.

## 10. Research Initiative

**Quantum Navigation Research (QNR)**

An independent research initiative exploring quantum sensing, precision measurement, computational physics, and GPS-independent navigation technologies.

---

*Exploring the scientific and computational foundations of navigation beyond GPS.*
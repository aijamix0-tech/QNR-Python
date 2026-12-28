
import numpy as np
import pyvista as pv

# ==========================================
# 1. WGS84 EARTH PARAMETERS
# ==========================================

a = 6378137.0
b = 6356752.314245

# Slightly raise grid lines above the surface
SCALE = 1.001

# ==========================================
# 2. GENERATE EARTH
# ==========================================

longitude = np.linspace(-180, 180, 3600)
latitude = np.linspace(-90, 90, 1801)

lon, lat = np.meshgrid(
    np.radians(longitude),
    np.radians(latitude)
)

X = a * np.cos(lat) * np.cos(lon)
Y = a * np.cos(lat) * np.sin(lon)
Z = b * np.sin(lat)

earth = pv.StructuredGrid(X, Y, Z)

# ==========================================
# 3. GEODETIC COORDINATE CONVERSION
# ==========================================

def surface_point(lat_deg, lon_deg, scale=SCALE):

    lat = np.radians(lat_deg)
    lon = np.radians(lon_deg)

    x = a * scale * np.cos(lat) * np.cos(lon)
    y = a * scale * np.cos(lat) * np.sin(lon)
    z = b * scale * np.sin(lat)

    return np.array([x, y, z])


# ==========================================
# 4. CREATE LATITUDE LINE
# ==========================================

def create_latitude_line(lat_deg):

    lons = np.linspace(-180, 180, 3600)

    points = np.array([
        surface_point(lat_deg, lon)
        for lon in lons
    ])

    return pv.lines_from_points(points)


# ==========================================
# 5. CREATE LONGITUDE LINE
# ==========================================

def create_longitude_line(lon_deg):

    lats = np.linspace(-90, 90, 3600)

    points = np.array([
        surface_point(lat, lon_deg)
        for lat in lats
    ])

    return pv.lines_from_points(points)


# ==========================================
# 6. PLOTTER
# ==========================================

plotter = pv.Plotter(window_size=(1400, 1000))

plotter.set_background("#EAF2F8")

# ==========================================
# 7. EARTH SURFACE
# ==========================================

plotter.add_mesh(
    earth,
    color="#4A90D9",
    opacity=1.0,
    smooth_shading=True,
    ambient=0.35,
    diffuse=0.7,
    specular=0.2,
    show_edges=False
)

# ==========================================
# 8. LATITUDE GRID
# ==========================================

for lat in range(-89, 90, 1):

    if lat == 0:
        continue

    line = create_latitude_line(lat)

    plotter.add_mesh(
        line,
        color="#FFFFFF",
        line_width=1
    )


# ==========================================
# 9. LONGITUDE GRID
# ==========================================

for lon in range(-180, 180, 1):

    if lon in (0, 90):
        continue

    line = create_longitude_line(lon)

    plotter.add_mesh(
        line,
        color="#FFFFFF",
        line_width=1
    )


# ==========================================
# 10. EQUATOR
# ==========================================

plotter.add_mesh(
    create_latitude_line(0),
    color="#00FFFF",
    line_width=6
)


# ==========================================
# 11. GREENWICH MERIDIAN
# ==========================================

plotter.add_mesh(
    create_longitude_line(0),
    color="#FF0000",
    line_width=6
)


# ==========================================
# 12. 90 DEGREE EAST MERIDIAN
# ==========================================

plotter.add_mesh(
    create_longitude_line(90),
    color="#FF8C00",
    line_width=5
)


# ==========================================
# 13. EARTH-CENTERED AXES
# ==========================================

axis_length = a * 1.35

# X axis
plotter.add_mesh(
    pv.Line((-axis_length, 0, 0),
            (axis_length, 0, 0)),
    color="#D00000",
    line_width=5
)

# Y axis
plotter.add_mesh(
    pv.Line((0, -axis_length, 0),
            (0, axis_length, 0)),
    color="#008000",
    line_width=5
)

# Z axis / rotational axis
plotter.add_mesh(
    pv.Line((0, 0, -axis_length),
            (0, 0, axis_length)),
    color="#202020",
    line_width=5
)


# ==========================================
# 14. POLE MARKERS
# ==========================================

plotter.add_mesh(
    pv.Sphere(radius=160000, center=(0, 0, b * SCALE)),
    color="#FF0000"
)

plotter.add_mesh(
    pv.Sphere(radius=160000, center=(0, 0, -b * SCALE)),
    color="#AA00FF"
)


# ==========================================
# 15. LABELS
# ==========================================

label_points = np.array([
    [axis_length, 0, 0],
    [0, axis_length, 0],
    [0, 0, axis_length],
    [0, 0, b * SCALE],
    [0, 0, -b * SCALE]
])

labels = [
    "X Axis (Greenwich)",
    "Y Axis (90 E)",
    "Z Axis (Rotation)",
    "North Pole",
    "South Pole"
]

plotter.add_point_labels(
    label_points,
    labels,
    font_size=18,
    point_size=10,
    text_color="black",
    shape_color="white",
    shape_opacity=0.9
)


# ==========================================
# 16. FINAL DISPLAY
# ==========================================

plotter.add_axes()

plotter.add_title(
    "WGS84 Earth-Centered Earth-Fixed Coordinate System",
    font_size=16,
    color="black"
)

plotter.show()

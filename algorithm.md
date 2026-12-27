WGS84 Earth Reference Ellipsoid Model

Objective: To calculate and display a three-dimensional mathematical model of Earth using the WGS84 reference ellipsoid.

Step-by-Step Algorithm

Step 1: Start the program

Step 2: Import the required Python libraries

	• Import NumPy for mathematical calculations and array generation.
	• Import Matplotlib for 3D visualization.

Step 3: Define the WGS84 Earth parameters

	• Set the equatorial radius: a = 6378137.0  meters.
	• Set the flattening  f = 1/298.257223563.
	
Step 4: Calculate the polar radius.

Use the formula:
b = a ( 1 - f )

Where:
	• a = Equatorial radius.
	• b = Polar radius.
	• f = Flattening.

Step 5: Display Earth parameters.

Print:

	• Equatorial radius in kilometers.
	• Polar radius in kilometers.
	• Flattening value.
	
Step 6: Generate latitude and longitude parameters.

	• Generate 100 equally spaced latitude values between pi / 2 and pi / 2.
	• Generate 150 equally spaced longitude values between  0 and 2 * pi.

Step 7: Generate coordinate grids.

Use meshgrid() to create combinations of latitude and longitude values.

Step 8: Calculate Cartesian coordinates.

For every latitude and longitude combination, calculate:

X = a * cos ( phi ) * cos ( lambda )
Y = a * cos ( phi ) * sin ( lambda )
Z = b * sin ( phi )

Where:

	• X = Cartesian X-coordinate.
	• Y = Cartesian Y-coordinate.
	• Z = Cartesian Z-coordinate.
	• phi = Parametric latitude.
	• lambda = Longitude.

Step 9: Convert coordinates into kilometers

Divide X, Y and Z by 1000.

Step 10: Create a 3D plotting environment

Use Matplotlib to create a three-dimensional figure.

Step 11: Draw the Earth ellipsoid

Use plot_surface() to display the calculated X, Y and Z coordinates as a 3D surface.

Step 12: Add visualization details

	• Add the title.
	• Label the X, Y and Z axes.
	• Apply the ocean color map.
	• Set the correct aspect ratio to represent Earth's flattened shape.

Step 13: Adjust the figure layout

Use plt.tight_layout() to arrange the visualization properly

Step 14: Display the Earth model

Use plt.show() to display the 3D Earth ellipsoid.

Step 15: End the program.

Output
This algo creates a mathematical representation of earth's WGS84 reference ellipsoid. It is not a physical model of earth. The latitude parameter used in this particular plotting algorithm is parametric latitude, not geodetic latitude.
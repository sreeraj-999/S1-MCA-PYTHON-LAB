from graphics import rectangle,circle
from graphics.three_d import cuboid,sphere
length=5
width=3
print("Area of a rectangle= ",rectangle.area(length,width))
print("Perimeter of a rectangle= ",rectangle.perimeter(length,width))

radius=4
print("Area of a circle= ",circle.area(radius))
print("Perimeter of a circle= ",circle.perimeter(radius))

c_length=3
c_width=2
c_height=4
print("Surface area of cuboid= ",cuboid.surface_area(c_length,c_width,c_height))
print("Volume of cuboid= ",cuboid.volume(c_length,c_width,c_height))

s_radius=2
print("Surface area of sphere= ",sphere.surface_area(s_radius))
print("Volume of sphere= ",sphere.volume(s_radius))

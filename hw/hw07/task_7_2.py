def area_rectangle(length, width):
    return length * width

def area_triangle(base, height):
    return 0.5 * base * height

def area_circle(radius):
    return 3.14159 * radius * radius

shape = input("Choose a shape (rectangle, triangle, circle): ")
if shape == "rectangle":
    length = float(input("Enter the length: "))
    width = float(input("Enter the width: "))
    area = area_rectangle(length, width)
    print("Area of rectangle:", area)
elif shape == "triangle":
    base = float(input("Enter the base: "))
    height = float(input("Enter the height: "))
    area = area_triangle(base, height)
    print("Area of triangle:", area)
elif shape == "circle":
    radius = float(input("Enter the radius: "))
    area = area_circle(radius)
    print("Area of circle:", area)
else:
    print("Invalid shape selected.")
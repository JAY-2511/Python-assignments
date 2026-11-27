def calculate_area(shape, a, b=0):

    if shape == "circle":
        area = 3.14 * a * a

    elif shape == "rectangle":
        area = a * b

    elif shape == "triangle":
        area = 0.5 * a * b

    else:
        print("Invalid Shape")
        return

    print("Area =", area)


print("1. Circle")
print("2. Rectangle")
print("3. Triangle")

choice = int(input("Enter your choice: "))

if choice == 1:
    r = float(input("Enter radius: "))
    calculate_area("circle", r)

elif choice == 2:
    l = float(input("Enter length: "))
    w = float(input("Enter width: "))
    calculate_area("rectangle", l, w)

elif choice == 3:
    b = float(input("Enter base: "))
    h = float(input("Enter height: "))
    calculate_area("triangle", b, h)

else:
    print("Invalid Choice")
from math import pi

def calc_area(r):
    return pi * r * r

def calc_circumference(r):
    return 2 * pi * r

def main():
    print("1. Find area")
    print("2. Find circumference")

    choice = int(input("Enter your choice: "))

    radius = float(input("Enter radius: "))
    if choice == 1:
        area = calc_area(radius)
        print("Area of circle:", area)
    elif choice == 2:
        circumference = calc_circumference(radius)
        print("Circumference of circle:", circumference)



if __name__ == '__main__':
    main()

def calc_area(b, h):
    return .5 * b * h

def calc_perimeter(s1, s2, s3):
    return s1 + s2 + s3

def main():
    print("1. Find area")
    print("2. Find perimeter")

    choice = int(input())
    if choice == 1:
        base = int(input("Enter base: "))
        height = int(input("Enter height: "))
        area = calc_area(base, height)
        print("Area of triangle: ", area)
    elif choice == 2:
        side1 = int(input("Enter side1: "))
        side2 = int(input("Enter side2: "))
        side3 = int(input("Enter side3: "))
        perimeter = calc_perimeter(side1, side2, side3)
        print("Perimeter of triangle: ", perimeter)

if __name__ == "__main__":
    main()
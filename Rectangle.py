def calc_area(l, w):
    return l * w

def calc_perimeter(l, w):
    return 2 * l + 2 * w

def main():
    print("1. Find area")
    print("2. Find perimeter")

    choice = int(input("Enter your choice: "))

    length = int(input("Enter length of rectangle: "))
    width = int(input("Enter width of rectangle: "))

    if choice == 1:
        area = calc_area(length, width)
        print("Area of rectangle is: ", area)
    elif choice == 2:
        perimeter = calc_perimeter(length, width)
        print("Perimeter of rectangle is: ", perimeter)


if __name__ == "__main__":
    main()
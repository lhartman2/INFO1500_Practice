import Rectangle
import Circle


def main():
    cont = "y"
    while cont == "y" or cont == "Y":
        print("1. Rectangle")
        print("2. Circle")
        print("3. Triangle")

        choice = int(input("Enter your choice: "))

        if choice == 1:
            Rectangle.main()
        elif choice == 2:
            Circle.main()
        elif choice == 3:
            pass

        cont = input("Do you want to continue? (y/n): ")

if __name__ == "__main__":
    main()
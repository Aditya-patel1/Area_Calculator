print("***** AREA CALCULATOR *****")

while True:
    print("""
Press 1 to get the area of Square
Press 2 to get the area of Rectangle
Press 3 to get the area of Circle
Press 4 to get the area of Triangle
""")

    choice = int(input("Enter a number between 1-4: "))

    if choice == 1:
        while True:
            side = float(input("Enter the length of one side: "))
            area = side ** 2
            print("The area of square is:", area)

            repeat = input("Do you want to try again with square? (yes/no): ")
            if repeat.lower() == "no":
                break

    elif choice == 2:
        while True:
            length = float(input("Enter the length of the rectangle: "))
            width = float(input("Enter the width of the rectangle: "))
            area = length * width
            print("The area of rectangle is:", area)

            repeat = input("Do you want to try again with rectangle? (yes/no): ")
            if repeat.lower() == "no":
                break

    elif choice == 3:
        while True:
            radius = float(input("Enter the radius of the circle: "))
            area = (22 / 7) * (radius ** 2)
            print("The area of the circle is:", area)

            repeat = input("Do you want to try again with circle? (yes/no): ")
            if repeat.lower() == "no":
                break

    elif choice == 4:
        while True:
            base = float(input("Enter the base of the triangle: "))
            height = float(input("Enter the height of the triangle: "))
            area = 0.5 * base * height
            print("The area of the triangle is:", area)

            repeat = input("Do you want to try again with triangle? (yes/no): ")
            if repeat.lower() == "no":
                break

    else:
        print("Invalid choice!")

    repeat1 = input("Do you want to repeat the menu again? (yes/no): ")
    if repeat1.lower() == "no":
        print("Thank you for using Area Calculator!")
        break

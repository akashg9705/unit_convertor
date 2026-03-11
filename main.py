def length_converter():
    print("\nLength Converter")
    print("1. Kilometers → Meters")
    print("2. Meters → Kilometers")
    print("3. Meters → Centimeters")

    choice = input("Choose option: ")
    value = float(input("Enter value: "))

    if choice == "1":
        print("Result:", value * 1000, "meters")

    elif choice == "2":
        print("Result:", value / 1000, "kilometers")

    elif choice == "3":
        print("Result:", value * 100, "centimeters")

    else:
        print("Invalid choice")


def weight_converter():
    print("\nWeight Converter")
    print("1. Kilograms → Grams")
    print("2. Grams → Kilograms")
    print("3. Kilograms → Pounds")

    choice = input("Choose option: ")
    value = float(input("Enter value: "))

    if choice == "1":
        print("Result:", value * 1000, "grams")

    elif choice == "2":
        print("Result:", value / 1000, "kg")

    elif choice == "3":
        print("Result:", value * 2.20462, "pounds")

    else:
        print("Invalid choice")


def temperature_converter():
    print("\nTemperature Converter")
    print("1. Celsius → Fahrenheit")
    print("2. Fahrenheit → Celsius")

    choice = input("Choose option: ")
    value = float(input("Enter value: "))

    if choice == "1":
        result = (value * 9/5) + 32
        print("Result:", result, "°F")

    elif choice == "2":
        result = (value - 32) * 5/9
        print("Result:", result, "°C")

    else:
        print("Invalid choice")


def main():

    while True:

        print("\n=== Unit Converter ===")
        print("1. Length")
        print("2. Weight")
        print("3. Temperature")
        print("4. Exit")

        choice = input("Choose category: ")

        if choice == "1":
            length_converter()

        elif choice == "2":
            weight_converter()

        elif choice == "3":
            temperature_converter()

        elif choice == "4":
            print("Goodbye")
            break

        else:
            print("Invalid option")


main()
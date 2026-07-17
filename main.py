from pint import UnitRegistry

ureg = UnitRegistry()
history = []
def convert(unit_type, supported_units):

    try:

        print(f"\nAvailable units: {supported_units}")

        value = float(input("\nEnter value: "))

        from_unit = input("From unit: ")

        to_unit = input("To unit: ")

        result = ureg.Quantity(value, from_unit).to(to_unit)

        print("\n" + "=" * 50)
        print(f"📏 {unit_type} Conversion")
        print("=" * 50)
        print(f"{value} {from_unit} = {result:.4f}")
        history.append(
            f"{unit_type}: {value} {from_unit} → {result:.4f}"
        )
        print("=" * 50)

    except Exception:

        print("\n❌ Invalid value or unit.")

while True:

    print("\n" + "=" * 50)
    print("🧮 UnitMaster")
    print("=" * 50)

    print("1. Length")
    print("2. Weight")
    print("3. Temperature")
    print("4. Speed")
    print("5. Storage")
    print("6. Time")
    print("7. Area")
    print("8. Volume")
    print("9. View History")
    print("0. Exit")

    choice = input("\nChoose an option: ")

    if choice == "1":
        convert(
            "Length",
            "m, km, cm, mm, ft, in, yd, mi"
        )


    elif choice == "2":

        convert(
            "Weight",
            "kg, g, mg, lb, oz, ton"
        )

    elif choice == "3":

        convert(
            "Temperature",
            "degC, degF, kelvin"
        )

    elif choice == "4":

        convert(
            "Speed",
            "m/s, km/h, mph"
        )

    elif choice == "5":

        convert(
            "Storage",
            "byte, KB, MB, GB, TB"
        )

    elif choice == "6":

        convert(
            "Time",
            "second, minute, hour, day"
        )

    elif choice == "7":

        convert(
            "Area",
            "m², km², cm², ft²"
        )

    elif choice == "8":

        convert(
            "Volume",
            "liter, milliliter, gallon"
        )


    elif choice == "9":

        print("\n" + "=" * 50)

        print("📜 Conversion History")

        print("=" * 50)

        if history:

            for item in history:
                print(item)


        else:

            print("No conversions yet.")

    elif choice == "0":

        print("\n👋 Thanks for using UnitMaster!")
        break

    else:

        print("\n🚧 This feature is coming soon!")
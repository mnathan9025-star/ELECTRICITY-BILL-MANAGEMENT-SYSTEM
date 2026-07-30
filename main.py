import json
import os

DATA_FILE = "data.json"

def load_data():
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, "r") as file:
            return json.load(file)
    return []

def save_data(consumers):
    with open(DATA_FILE, "w") as file:
        json.dump(consumers, file, indent=4)

consumers = load_data()

while True:
    print("\n===================================")
    print(" ELECTRICITY BILL MANAGEMENT SYSTEM")
    print("===================================")
    print("1. Add Consumer")
    print("2. View Consumers")
    print("3. Search Consumer")
    print("4. Calculate Bill")
    print("5. Update Consumer")
    print("6. Delete Consumer")
    print("7. Exit")

    choice = input("\nEnter your choice: ")

    if choice == "1":

        cid = input("Enter Consumer ID: ")
        name = input("Enter Consumer Name: ")
        units = int(input("Enter Units Consumed: "))

        consumer = {
            "id": cid,
            "name": name,
            "units": units
        }

        consumers.append(consumer)
        save_data(consumers)

        print("Consumer Added Successfully!")

    elif choice == "2":

        if len(consumers) == 0:
            print("No Consumers Found.")
        else:
            print("\n--------------------------------------------")
            print("ID\tName\t\tUnits")
            print("--------------------------------------------")

            for c in consumers:
                print(c["id"], "\t", c["name"], "\t", c["units"])

    elif choice == "3":

        cid = input("Enter Consumer ID: ")

        found = False

        for c in consumers:
            if c["id"] == cid:
                print("\nConsumer Found")
                print("ID    :", c["id"])
                print("Name  :", c["name"])
                print("Units :", c["units"])
                found = True
                break

        if not found:
            print("Consumer Not Found")

    elif choice == "4":

        cid = input("Enter Consumer ID: ")

        found = False

        for c in consumers:

            if c["id"] == cid:

                units = c["units"]

                if units <= 100:
                    bill = units * 1.5
                elif units <= 200:
                    bill = (100 * 1.5) + ((units - 100) * 2.5)
                else:
                    bill = (100 * 1.5) + (100 * 2.5) + ((units - 200) * 4)

                print("\nConsumer :", c["name"])
                print("Units    :", units)
                print("Bill     : ₹", bill)

                found = True
                break

        if not found:
            print("Consumer Not Found")

    elif choice == "5":

        cid = input("Enter Consumer ID to Update: ")

        found = False

        for c in consumers:

            if c["id"] == cid:

                c["name"] = input("Enter New Name: ")
                c["units"] = int(input("Enter New Units: "))

                save_data(consumers)

                print("Consumer Updated Successfully!")

                found = True
                break

        if not found:
            print("Consumer Not Found")

    elif choice == "6":

        cid = input("Enter Consumer ID to Delete: ")

        found = False

        for c in consumers:

            if c["id"] == cid:

                consumers.remove(c)

                save_data(consumers)

                print("Consumer Deleted Successfully!")

                found = True
                break

        if not found:
            print("Consumer Not Found")

    elif choice == "7":

        print("\nThank you for using the system!")
        break

    else:

        print("Invalid Choice")

import json
import math
import os

# ==========================================
# PARKING MANAGEMENT SYSTEM
# ==========================================

TOTAL_SLOTS = 5
CAR_RATE = 20
BIKE_RATE = 10
FILE_NAME = "parking.txt"


# ==========================================
# 1. CREATE PARKING SLOTS
# ==========================================

def create_parking_slots():
    return [None] * TOTAL_SLOTS


# ==========================================
# 2. SAVE PARKING DATA
# ==========================================

def save_data():
    with open(FILE_NAME, "w") as file:
        json.dump(parking_slots, file, indent=4)


# ==========================================
# 3. LOAD PARKING DATA
# ==========================================

def load_data():

    if os.path.exists(FILE_NAME):

        try:
            with open(FILE_NAME, "r") as file:
                data = json.load(file)

            if isinstance(data, list) and len(data) == TOTAL_SLOTS:
                return data

        except (json.JSONDecodeError, OSError):
            print("Warning: Could not load saved data.")

    return create_parking_slots()


# ==========================================
# 4. VALIDATE VEHICLE NUMBER
# ==========================================

def validate_vehicle_number(number):

    number = number.strip().upper()

    cleaned_number = number.replace(" ", "").replace("-", "")

    if len(cleaned_number) < 6:
        return False

    if not cleaned_number.isalnum():
        return False

    return True


# ==========================================
# 5. CALCULATE PARKING FEE
# ==========================================

def calculate_fee(vehicle_type, hours):

    charged_hours = max(1, math.ceil(hours))

    if vehicle_type == "car":

        fee = charged_hours * CAR_RATE

    elif vehicle_type == "bike":

        fee = charged_hours * BIKE_RATE

    else:

        return None, None

    return charged_hours, fee


# ==========================================
# 6. VEHICLE ENTRY
# ==========================================

def vehicle_entry():

    print("\n========== VEHICLE ENTRY ==========")

    vehicle_number = input("Enter vehicle number: ").strip().upper()

    # Validate vehicle number

    if not validate_vehicle_number(vehicle_number):

        print("Invalid vehicle number.")
        return

    # Check duplicate vehicle

    for vehicle in parking_slots:

        if vehicle is not None:

            if vehicle["number"] == vehicle_number:

                print("Vehicle", vehicle_number, "is already parked.")
                return

    # Enter vehicle type

    vehicle_type = input("Enter vehicle type (car/bike): ")

    vehicle_type = vehicle_type.strip().lower()

    # Validate vehicle type

    if vehicle_type not in ["car", "bike"]:

        print("Invalid type. Enter car or bike.")
        return

    # Find an empty slot

    for index in range(TOTAL_SLOTS):

        if parking_slots[index] is None:

            parking_slots[index] = {

                "number": vehicle_number,
                "type": vehicle_type

            }

            # Save data

            save_data()

            print("\nVehicle", vehicle_number,
                  "parked in slot", index + 1)

            print("Slots free:",
                  parking_slots.count(None))

            return

    print("Parking lot is full. No slots available.")


# ==========================================
# 7. VEHICLE EXIT
# ==========================================

def vehicle_exit():

    print("\n========== VEHICLE EXIT ==========")

    vehicle_number = input("Enter vehicle number: ").strip().upper()

    # Validate vehicle number

    if not validate_vehicle_number(vehicle_number):

        print("Invalid vehicle number.")
        return

    # Search vehicle

    for index in range(TOTAL_SLOTS):

        vehicle = parking_slots[index]

        if vehicle is not None:

            if vehicle["number"] == vehicle_number:

                # Enter parking hours

                try:

                    hours = float(input("Enter parking hours: "))

                    if not math.isfinite(hours) or hours <= 0:

                        print("Invalid parking hours.")
                        return

                except ValueError:

                    print("Please enter valid numeric hours.")
                    return

                # Calculate parking fee

                charged_hours, fee = calculate_fee(
                    vehicle["type"], hours
                )

                # Display parking bill

                print("\n========== PARKING BILL ==========")

                print("Vehicle:", vehicle_number)

                print("Type:", vehicle["type"])

                print("Hours charged:", charged_hours)

                print("Fee: Rs.", fee)

                # Free the parking slot

                parking_slots[index] = None

                # Save updated data

                save_data()

                print("Slot", index + 1, "is now free.")

                return

    print("Vehicle", vehicle_number, "not found.")


# ==========================================
# 8. PARKING STATUS
# ==========================================

def parking_status():

    print("\n========== PARKING STATUS ==========")

    occupied = 0

    for index in range(TOTAL_SLOTS):

        vehicle = parking_slots[index]

        if vehicle is None:

            print("Slot", index + 1, ": Free")

        else:

            occupied += 1

            print("Slot", index + 1, ":",
                  vehicle["number"], "-", vehicle["type"])

    free_slots = TOTAL_SLOTS - occupied

    print("\nTotal slots:", TOTAL_SLOTS)

    print("Occupied slots:", occupied)

    print("Slots free:", free_slots, "of", TOTAL_SLOTS)


# ==========================================
# 9. MAIN PROGRAM
# ==========================================

parking_slots = load_data()


while True:

    print("\n")
    print("======================================")
    print("       PARKING MANAGEMENT SYSTEM")
    print("======================================")

    print("1. Vehicle Entry")

    print("2. Vehicle Exit")

    print("3. Parking Status")

    print("4. Exit Program")

    print("======================================")

    choice = input("Enter your choice: ")

    # Menu option 1: Entry

    if choice == "1":

        vehicle_entry()

    # Menu option 2: Exit

    elif choice == "2":

        vehicle_exit()

    # Menu option 3: Status

    elif choice == "3":

        parking_status()

    # Menu option 4: Close program

    elif choice == "4":

        print("\nThank you for using Parking Management System.")

        break

    # Invalid menu option

    else:

        print("Invalid menu option. Please try again.")
"""Smart Delivery Management System - Assignment 02 console application.

Run it with:              python main.py
Run it with sample data:  python main.py < sample_input.txt
"""

from src.delivery_address import DeliveryAddress
from src.delivery_center import DeliveryCenter
from src.express_shipment import ExpressShipment
from src.international_shipment import InternationalShipment
from src.standard_shipment import StandardShipment


def read_address():
    """Read a delivery address from the user."""
    city = input("City: ").strip()
    street = input("Street: ").strip()
    building_number = int(input("Building Number: "))
    return DeliveryAddress(city, street, building_number)


def read_shipment_data():
    """Read the data that every shipment type shares."""
    tracking_code = input("Tracking Code: ").strip()
    description = input("Description: ").strip()
    weight = float(input("Weight: "))
    delivery_fee = float(input("Delivery Fee: "))
    address = read_address()
    return tracking_code, description, weight, delivery_fee, address


def read_standard_shipment():
    """Read the data of a standard shipment."""
    print("\nStandard Shipment")
    tracking_code, description, weight, delivery_fee, address = read_shipment_data()
    return StandardShipment(tracking_code, description, weight, delivery_fee, address)


def read_express_shipment():
    """Read the data of an express shipment."""
    print("\nExpress Shipment")
    tracking_code, description, weight, delivery_fee, address = read_shipment_data()
    extra_fee = float(input("Extra Fee: "))
    return ExpressShipment(tracking_code, description, weight, delivery_fee,
                           address, extra_fee)


def read_international_shipment():
    """Read the data of an international shipment."""
    print("\nInternational Shipment")
    tracking_code, description, weight, delivery_fee, address = read_shipment_data()
    destination_country = input("Destination Country: ").strip()
    customs_fee = float(input("Customs Fee: "))
    return InternationalShipment(tracking_code, description, weight, delivery_fee,
                                 address, destination_country, customs_fee)


def main():
    # 1 + 2. Create a DeliveryCenter with the name the user enters.
    center_name = input("Enter Delivery Center Name: ").strip()
    center = DeliveryCenter(center_name)

    # 3, 4, 5. Create one shipment of each type, reading its data from the user.
    shipments = [
        read_standard_shipment(),
        read_express_shipment(),
        read_international_shipment(),
    ]

    # 6 + 7. Add the shipments to the delivery center.
    print()
    for shipment in shipments:
        if center.add_shipment(shipment):
            print("Shipment Added Successfully.")
        else:
            print("Delivery Center Is Full.")

    # 8. Print all shipments.
    print()
    center.print_all_shipments()

    # 9. Search for a shipment using its tracking code.
    tracking_code = input("Enter a tracking code to search: ").strip()
    found = center.find_shipment(tracking_code)
    if found is not None:
        print("\nShipment Found:")
        found.print_shipment()
    else:
        print("\nShipment Not Found.")

    # 10. Remove one shipment using its tracking code.
    tracking_code = input("\nEnter a tracking code to remove: ").strip()
    if center.remove_shipment(tracking_code):
        print("\nShipment Removed Successfully.")
    else:
        print("\nShipment Not Found.")

    # 11. Print the remaining shipments.
    print()
    center.print_all_shipments()


if __name__ == "__main__":
    main()

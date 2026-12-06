# Smart Delivery Management System - Assignment 02

An Object-Oriented Programming assignment in Python 3. Assignment 01 built a small
delivery system with a single `Shipment` class. This version refactors that project
so the system can handle **three kinds of shipment** using **inheritance and
polymorphism**, while keeping the existing functionality.

## What the program does

A `DeliveryCenter` stores up to 20 shipments. The console application:

1. Creates a delivery center.
2. Reads the center name from the user.
3. Creates one `StandardShipment`, one `ExpressShipment` and one `InternationalShipment`,
   reading all of their data from the user.
4. Adds the three shipments to the center.
5. Prints all shipments.
6. Searches for a shipment by its tracking code.
7. Removes a shipment by its tracking code.
8. Prints the remaining shipments.

## Classes

| Class | Responsibility |
| --- | --- |
| `DeliveryAddress` | Holds the city, street and building number, and returns the full address as one string. |
| `Shipment` | The base class: tracking code, description, weight, delivery fee and destination, with all of the Assignment 01 validation. |
| `StandardShipment` | Inherits from `Shipment` and adds no properties. |
| `ExpressShipment` | Adds `ExtraFee` (>= 0) and overrides `EstimatedCost`. |
| `InternationalShipment` | Adds `DestinationCountry` (not empty) and `CustomsFee` (>= 0) and overrides `EstimatedCost`. |
| `DeliveryCenter` | Center name plus a private fixed array of 20 shipments, with the indexers, `AddShipment`, `RemoveShipment` and `PrintAllShipments`. |

### Cost formulas

| Type | Estimated cost |
| --- | --- |
| `StandardShipment` | `DeliveryFee + Weight * 5` |
| `ExpressShipment` | `DeliveryFee + Weight * 5 + ExtraFee` |
| `InternationalShipment` | `DeliveryFee + Weight * 5 + CustomsFee` |

## Project layout

```
smart-delivery-management-system-a02/
├── main.py                          # console application (Main steps 1 to 11)
├── sample_input.txt                 # input that produces the sample run below
├── requirements.txt                 # no third-party packages needed
├── src/
│   ├── __init__.py
│   ├── delivery_address.py
│   ├── shipment.py                  # base class
│   ├── standard_shipment.py
│   ├── express_shipment.py
│   ├── international_shipment.py
│   └── delivery_center.py
└── tests/
    ├── test_shipment.py             # base class validation and cost
    ├── test_shipment_types.py       # the three subclasses and polymorphism
    ├── test_delivery_center.py      # capacity, indexers, add/remove, printing
    └── test_console_app.py          # runs main.py end to end with sample_input.txt
```

## How to run

Python 3.8 or newer is needed (no other packages).

```bash
python main.py
```

The program asks for the center name, then for the data of the three shipments.
To run it with the sample data in `sample_input.txt`:

```bash
python main.py < sample_input.txt
```

On Windows, use `py main.py` if `python` is not on the PATH.

## How to run the tests

```bash
python -m unittest discover -s tests -v
```

36 tests covering the cost formulas, the validation rules, the indexers, `AddShipment`,
`RemoveShipment`, and a full run of the console application.

## Sample run

Input (`sample_input.txt`):

```
Cairo Center
SH001 / Laptop / 3 / 80 / Cairo / Tahrir Street / 15
SH002 / Mobile Phone / 2 / 60 / Giza / Nasr Street / 22 / 30
SH003 / Television / 8 / 120 / Cairo / Corniche Street / 7 / Germany / 100
SH001
SH002
```

(The file has one value per line; the slashes above only group the values.)

Output:

```
Enter Delivery Center Name: Cairo Center

Standard Shipment
Tracking Code: SH001
Description: Laptop
Weight: 3
Delivery Fee: 80
City: Cairo
Street: Tahrir Street
Building Number: 15

Express Shipment
Tracking Code: SH002
Description: Mobile Phone
Weight: 2
Delivery Fee: 60
City: Giza
Street: Nasr Street
Building Number: 22
Extra Fee: 30

International Shipment
Tracking Code: SH003
Description: Television
Weight: 8
Delivery Fee: 120
City: Cairo
Street: Corniche Street
Building Number: 7
Destination Country: Germany
Customs Fee: 100

Shipment Added Successfully.
Shipment Added Successfully.
Shipment Added Successfully.

=========================================
Delivery Center : Cairo Center
=========================================
Standard Shipment

Tracking Code : SH001
Description   : Laptop
Weight        : 3 KG
Delivery Fee  : 80 EGP
Estimated Cost: 95 EGP

-----------------------------------------

Express Shipment

Tracking Code : SH002
Description   : Mobile Phone
Weight        : 2 KG
Delivery Fee  : 60 EGP
Extra Fee     : 30 EGP
Estimated Cost: 100 EGP

-----------------------------------------

International Shipment

Tracking Code : SH003
Description         : Television
Weight              : 8 KG
Delivery Fee        : 120 EGP
Destination Country : Germany
Customs Fee         : 100 EGP
Estimated Cost      : 260 EGP

Enter a tracking code to search: SH001

Shipment Found:
Tracking Code : SH001
Description   : Laptop
Weight        : 3 KG
Delivery Fee  : 80 EGP
Estimated Cost: 95 EGP

Enter a tracking code to remove: SH002

Shipment Removed Successfully.

=========================================
Delivery Center : Cairo Center
=========================================
Standard Shipment

Tracking Code : SH001
Description   : Laptop
Weight        : 3 KG
Delivery Fee  : 80 EGP
Estimated Cost: 95 EGP

-----------------------------------------

International Shipment

Tracking Code : SH003
Description         : Television
Weight              : 8 KG
Delivery Fee        : 120 EGP
Destination Country : Germany
Customs Fee         : 100 EGP
Estimated Cost      : 260 EGP
```

## Design explanation

`Shipment` is the base class and holds the data every shipment shares, with the
Assignment 01 rules: the tracking code is read-only, the description, weight,
delivery fee and destination are validated in their property setters, and the fee
only changes through `update_delivery_fee()`. `EstimatedCost` is a calculated
property, so it always reflects the current values.

`StandardShipment`, `ExpressShipment` and `InternationalShipment` inherit from
`Shipment`. Each subclass only adds what is different: `ExpressShipment` adds
`ExtraFee`, `InternationalShipment` adds `DestinationCountry` and `CustomsFee`, and
both override `EstimatedCost` to include their fee. Because `DeliveryCenter` stores
them all as `Shipment`, `PrintAllShipments` calls `print_shipment()` once and each
object prints its own fields: that is polymorphism.

`DeliveryCenter` keeps the private fixed array of 20 shipments, the Assignment 01
indexers (`__getitem__` / `__setitem__`, returning `None` for a bad index), and
`add_shipment()`, which fills the first free position. `remove_shipment()` searches
by tracking code, sets that position back to `None` and returns `True`, or returns
`False` when no shipment matches.

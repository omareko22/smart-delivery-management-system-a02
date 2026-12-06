import unittest

from src.delivery_address import DeliveryAddress
from src.shipment import Shipment


def make_address():
    return DeliveryAddress("Cairo", "Tahrir Street", 15)


class ShipmentTests(unittest.TestCase):
    def test_estimated_cost_is_fee_plus_weight_times_five(self):
        shipment = Shipment("SH001", "Laptop", 3, 80, make_address())
        self.assertEqual(shipment.estimated_cost, 95)

    def test_tracking_code_is_read_only(self):
        shipment = Shipment("SH001", "Laptop", 3, 80, make_address())
        with self.assertRaises(AttributeError):
            shipment.tracking_code = "SH999"

    def test_description_cannot_be_empty(self):
        with self.assertRaises(ValueError):
            Shipment("SH001", "   ", 3, 80, make_address())

    def test_weight_must_be_greater_than_zero(self):
        with self.assertRaises(ValueError):
            Shipment("SH001", "Laptop", 0, 80, make_address())

    def test_delivery_fee_must_be_greater_than_zero(self):
        with self.assertRaises(ValueError):
            Shipment("SH001", "Laptop", 3, 0, make_address())

    def test_update_delivery_fee_changes_the_cost(self):
        shipment = Shipment("SH001", "Laptop", 3, 80, make_address())
        shipment.update_delivery_fee(100)
        self.assertEqual(shipment.estimated_cost, 115)

    def test_update_delivery_fee_ignores_a_zero_fee(self):
        shipment = Shipment("SH001", "Laptop", 3, 80, make_address())
        shipment.update_delivery_fee(0)
        self.assertEqual(shipment.delivery_fee, 80)

    def test_destination_must_be_an_address(self):
        with self.assertRaises(ValueError):
            Shipment("SH001", "Laptop", 3, 80, "Cairo")


if __name__ == "__main__":
    unittest.main()

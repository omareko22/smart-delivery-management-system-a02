import unittest
from contextlib import redirect_stdout
import io

from src.delivery_address import DeliveryAddress
from src.express_shipment import ExpressShipment
from src.international_shipment import InternationalShipment
from src.shipment import Shipment
from src.standard_shipment import StandardShipment


def make_address():
    return DeliveryAddress("Cairo", "Tahrir Street", 15)


class StandardShipmentTests(unittest.TestCase):
    def test_inherits_from_shipment(self):
        shipment = StandardShipment("SH001", "Laptop", 3, 80, make_address())
        self.assertIsInstance(shipment, Shipment)

    def test_estimated_cost_has_no_extra_fee(self):
        shipment = StandardShipment("SH001", "Laptop", 3, 80, make_address())
        self.assertEqual(shipment.estimated_cost, 95)


class ExpressShipmentTests(unittest.TestCase):
    def test_inherits_from_shipment(self):
        shipment = ExpressShipment("SH002", "Mobile Phone", 2, 60, make_address(), 30)
        self.assertIsInstance(shipment, Shipment)

    def test_estimated_cost_adds_the_extra_fee(self):
        shipment = ExpressShipment("SH002", "Mobile Phone", 2, 60, make_address(), 30)
        self.assertEqual(shipment.estimated_cost, 100)

    def test_extra_fee_may_be_zero(self):
        shipment = ExpressShipment("SH002", "Mobile Phone", 2, 60, make_address(), 0)
        self.assertEqual(shipment.estimated_cost, 70)

    def test_negative_extra_fee_is_rejected(self):
        with self.assertRaises(ValueError):
            ExpressShipment("SH002", "Mobile Phone", 2, 60, make_address(), -1)

    def test_extra_fee_can_be_updated(self):
        shipment = ExpressShipment("SH002", "Mobile Phone", 2, 60, make_address(), 30)
        shipment.extra_fee = 50
        self.assertEqual(shipment.estimated_cost, 120)

    def test_negative_extra_fee_update_is_rejected(self):
        shipment = ExpressShipment("SH002", "Mobile Phone", 2, 60, make_address(), 30)
        with self.assertRaises(ValueError):
            shipment.extra_fee = -5


class InternationalShipmentTests(unittest.TestCase):
    def test_inherits_from_shipment(self):
        shipment = InternationalShipment(
            "SH003", "Television", 8, 120, make_address(), "Germany", 100)
        self.assertIsInstance(shipment, Shipment)

    def test_estimated_cost_adds_the_customs_fee(self):
        shipment = InternationalShipment(
            "SH003", "Television", 8, 120, make_address(), "Germany", 100)
        self.assertEqual(shipment.estimated_cost, 260)

    def test_customs_fee_may_be_zero(self):
        shipment = InternationalShipment(
            "SH003", "Television", 8, 120, make_address(), "Germany", 0)
        self.assertEqual(shipment.estimated_cost, 160)

    def test_negative_customs_fee_is_rejected(self):
        with self.assertRaises(ValueError):
            InternationalShipment(
                "SH003", "Television", 8, 120, make_address(), "Germany", -10)

    def test_destination_country_cannot_be_empty(self):
        for country in ("", "   ", None):
            with self.assertRaises(ValueError):
                InternationalShipment(
                    "SH003", "Television", 8, 120, make_address(), country, 100)


class PolymorphismTests(unittest.TestCase):
    def test_each_type_prints_its_own_fields(self):
        shipments = [
            (StandardShipment("SH001", "Laptop", 3, 80, make_address()), "95 EGP"),
            (ExpressShipment("SH002", "Mobile Phone", 2, 60, make_address(), 30),
             "Extra Fee     : 30 EGP"),
            (InternationalShipment("SH003", "Television", 8, 120, make_address(),
                                   "Germany", 100),
             "Destination Country : Germany"),
        ]
        for shipment, expected_line in shipments:
            output = io.StringIO()
            with redirect_stdout(output):
                shipment.print_shipment()
            self.assertIn(expected_line, output.getvalue())


if __name__ == "__main__":
    unittest.main()

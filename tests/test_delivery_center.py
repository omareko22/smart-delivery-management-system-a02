import unittest
from contextlib import redirect_stdout
import io

from src.delivery_address import DeliveryAddress
from src.delivery_center import DeliveryCenter
from src.express_shipment import ExpressShipment
from src.international_shipment import InternationalShipment
from src.standard_shipment import StandardShipment


def make_address():
    return DeliveryAddress("Cairo", "Tahrir Street", 15)


def make_shipment(tracking_code):
    return StandardShipment(tracking_code, "Laptop", 3, 80, make_address())


class DeliveryCenterTests(unittest.TestCase):
    def setUp(self):
        self.center = DeliveryCenter("Cairo Center")

    def test_center_name_is_stored(self):
        self.assertEqual(self.center.center_name, "Cairo Center")

    def test_center_name_cannot_be_empty(self):
        with self.assertRaises(ValueError):
            DeliveryCenter("   ")

    def test_capacity_is_twenty(self):
        self.assertEqual(DeliveryCenter.CAPACITY, 20)
        for number in range(20):
            self.assertTrue(self.center.add_shipment(make_shipment(f"SH{number:03d}")))
        self.assertFalse(self.center.add_shipment(make_shipment("SH999")))

    def test_add_shipment_fills_the_first_free_position(self):
        first = make_shipment("SH001")
        second = make_shipment("SH002")
        self.center.add_shipment(first)
        self.center.add_shipment(second)
        self.assertIs(self.center[0], first)
        self.assertIs(self.center[1], second)

    def test_indexer_returns_none_for_a_bad_index(self):
        self.assertIsNone(self.center[-1])
        self.assertIsNone(self.center[20])
        self.assertIsNone(self.center["a"])

    def test_indexer_setter_ignores_a_bad_index(self):
        shipment = make_shipment("SH001")
        self.center[25] = shipment
        self.assertIsNone(self.center[25])

    def test_remove_shipment_returns_true_and_frees_the_position(self):
        shipment = make_shipment("SH001")
        self.center.add_shipment(shipment)
        self.assertTrue(self.center.remove_shipment("SH001"))
        self.assertIsNone(self.center[0])

    def test_remove_shipment_returns_false_when_not_found(self):
        self.center.add_shipment(make_shipment("SH001"))
        self.assertFalse(self.center.remove_shipment("SH999"))

    def test_remove_shipment_ignores_letter_case(self):
        self.center.add_shipment(make_shipment("SH001"))
        self.assertTrue(self.center.remove_shipment("sh001"))

    def test_find_shipment_returns_the_shipment(self):
        shipment = make_shipment("SH001")
        self.center.add_shipment(shipment)
        self.assertIs(self.center.find_shipment("SH001"), shipment)
        self.assertIsNone(self.center.find_shipment("SH999"))

    def test_removed_position_is_reused_by_the_next_add(self):
        self.center.add_shipment(make_shipment("SH001"))
        self.center.add_shipment(make_shipment("SH002"))
        self.center.remove_shipment("SH001")
        replacement = make_shipment("SH003")
        self.center.add_shipment(replacement)
        self.assertIs(self.center[0], replacement)

    def test_print_all_shipments_shows_the_center_and_each_type(self):
        self.center.add_shipment(make_shipment("SH001"))
        self.center.add_shipment(
            ExpressShipment("SH002", "Mobile Phone", 2, 60, make_address(), 30))
        self.center.add_shipment(
            InternationalShipment("SH003", "Television", 8, 120, make_address(),
                                  "Germany", 100))
        output = io.StringIO()
        with redirect_stdout(output):
            self.center.print_all_shipments()
        text = output.getvalue()
        self.assertIn("Delivery Center : Cairo Center", text)
        self.assertIn("Standard Shipment", text)
        self.assertIn("Express Shipment", text)
        self.assertIn("International Shipment", text)


if __name__ == "__main__":
    unittest.main()

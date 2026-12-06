from src.shipment import Shipment


class StandardShipment(Shipment):
    """A normal shipment. It adds nothing to Shipment, it only gives the
    shipment type a name."""

    TYPE_NAME = "Standard Shipment"

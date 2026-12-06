from src.delivery_address import DeliveryAddress


class Shipment:
    """A shipment with a tracking code, description, weight, delivery fee
    and destination address."""

    # Name printed above the details of this kind of shipment.
    TYPE_NAME = "Shipment"

    def __init__(self, tracking_code, description, weight, delivery_fee, destination):
        """Initialize the shipment with the given values."""
        if not isinstance(tracking_code, str) or not tracking_code.strip():
            raise ValueError("Tracking code cannot be empty.")
        self._tracking_code = tracking_code.strip()
        self.description = description
        self.weight = weight
        self._delivery_fee = delivery_fee
        self.destination = destination

        if not isinstance(delivery_fee, (int, float)) or delivery_fee <= 0:
            raise ValueError("Delivery fee must be a number greater than zero.")

    # TrackingCode is read-only from outside: there is no setter.
    @property
    def tracking_code(self):
        return self._tracking_code

    @property
    def description(self):
        return self._description

    @description.setter
    def description(self, value):
        if not isinstance(value, str) or not value.strip():
            raise ValueError("Description cannot be empty.")
        self._description = value.strip()

    @property
    def weight(self):
        return self._weight

    @weight.setter
    def weight(self, value):
        if not isinstance(value, (int, float)) or value <= 0:
            raise ValueError("Weight must be a number greater than zero.")
        self._weight = value

    # DeliveryFee has a public getter and a private setter.
    # Outside code changes it only through update_delivery_fee().
    @property
    def delivery_fee(self):
        return self._delivery_fee

    @property
    def destination(self):
        return self._destination

    @destination.setter
    def destination(self, value):
        if not isinstance(value, DeliveryAddress):
            raise ValueError("Destination must be a DeliveryAddress object.")
        self._destination = value

    @property
    def estimated_cost(self):
        """Calculated property: delivery fee + (weight * 5)."""
        return self._delivery_fee + (self._weight * 5)

    def update_delivery_fee(self, new_fee):
        """Update the delivery fee only when the new fee is greater than zero."""
        if new_fee > 0:
            self._delivery_fee = new_fee

    def print_shipment(self):
        """Print all shipment information, including the estimated cost."""
        self._print_field("Tracking Code", self.tracking_code, 14)
        self._print_details()

    def _print_details(self, width=14):
        """Print the fields below the tracking code, lined up on `width`."""
        self._print_field("Description", self.description, width)
        self._print_field("Weight", f"{self.weight:g} KG", width)
        self._print_field("Delivery Fee", f"{self.delivery_fee:g} EGP", width)
        self._print_field("Estimated Cost", f"{self.estimated_cost:g} EGP", width)

    @staticmethod
    def _print_field(label, value, width):
        """Print one "Label : value" line with the label padded to width."""
        print(f"{label:<{width}}: {value}")

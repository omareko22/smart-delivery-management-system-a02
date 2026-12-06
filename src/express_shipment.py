from src.shipment import Shipment


class ExpressShipment(Shipment):
    """A fast shipment that costs an extra fee on top of the normal cost."""

    TYPE_NAME = "Express Shipment"

    def __init__(self, tracking_code, description, weight, delivery_fee,
                 destination, extra_fee):
        """Initialize the inherited values, then the extra fee."""
        super().__init__(tracking_code, description, weight, delivery_fee, destination)
        self.extra_fee = extra_fee

    @property
    def extra_fee(self):
        return self._extra_fee

    @extra_fee.setter
    def extra_fee(self, value):
        if not isinstance(value, (int, float)) or value < 0:
            raise ValueError("Extra fee must be zero or greater.")
        self._extra_fee = value

    @property
    def estimated_cost(self):
        """Delivery fee + (weight * 5) + extra fee."""
        return self._delivery_fee + (self._weight * 5) + self._extra_fee

    def _print_details(self, width=14):
        """Print the inherited fields, plus the extra fee."""
        self._print_field("Description", self.description, width)
        self._print_field("Weight", f"{self.weight:g} KG", width)
        self._print_field("Delivery Fee", f"{self.delivery_fee:g} EGP", width)
        self._print_field("Extra Fee", f"{self.extra_fee:g} EGP", width)
        self._print_field("Estimated Cost", f"{self.estimated_cost:g} EGP", width)

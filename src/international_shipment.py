from src.shipment import Shipment


class InternationalShipment(Shipment):
    """A shipment that leaves the country, so it costs a customs fee."""

    TYPE_NAME = "International Shipment"

    def __init__(self, tracking_code, description, weight, delivery_fee,
                 destination, destination_country, customs_fee):
        """Initialize the inherited values, then the country and customs fee."""
        super().__init__(tracking_code, description, weight, delivery_fee, destination)
        self.destination_country = destination_country
        self.customs_fee = customs_fee

    @property
    def destination_country(self):
        return self._destination_country

    @destination_country.setter
    def destination_country(self, value):
        if not isinstance(value, str) or not value.strip():
            raise ValueError("Destination country cannot be empty.")
        self._destination_country = value.strip()

    @property
    def customs_fee(self):
        return self._customs_fee

    @customs_fee.setter
    def customs_fee(self, value):
        if not isinstance(value, (int, float)) or value < 0:
            raise ValueError("Customs fee must be zero or greater.")
        self._customs_fee = value

    @property
    def estimated_cost(self):
        """Delivery fee + (weight * 5) + customs fee."""
        return self._delivery_fee + (self._weight * 5) + self._customs_fee

    def _print_details(self, width=20):
        """Print the inherited fields, plus the country and the customs fee.
        A wider column is used here so "Destination Country" fits."""
        self._print_field("Description", self.description, width)
        self._print_field("Weight", f"{self.weight:g} KG", width)
        self._print_field("Delivery Fee", f"{self.delivery_fee:g} EGP", width)
        self._print_field("Destination Country", self.destination_country, width)
        self._print_field("Customs Fee", f"{self.customs_fee:g} EGP", width)
        self._print_field("Estimated Cost", f"{self.estimated_cost:g} EGP", width)

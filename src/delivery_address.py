class DeliveryAddress:
    """A delivery address: city, street and building number."""

    def __init__(self, city, street, building_number):
        """Initialize all address fields."""
        self.city = city
        self.street = street
        self.building_number = building_number

    def get_full_address(self):
        """Return the complete address as one string."""
        return f"{self.building_number} {self.street}, {self.city}"

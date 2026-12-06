from src.shipment import Shipment


class DeliveryCenter:
    """A delivery center that stores up to 20 shipments in fixed positions."""

    CAPACITY = 20

    def __init__(self, center_name):
        """Create an empty delivery center with the given name."""
        self.center_name = center_name
        self._shipments = [None] * DeliveryCenter.CAPACITY

    @property
    def center_name(self):
        return self._center_name

    @center_name.setter
    def center_name(self, value):
        if not isinstance(value, str) or not value.strip():
            raise ValueError("Center name cannot be empty.")
        self._center_name = value.strip()

    def __getitem__(self, index):
        """Indexer getter: return the shipment at index, or None if the index is invalid."""
        if not isinstance(index, int) or index < 0 or index >= DeliveryCenter.CAPACITY:
            return None
        return self._shipments[index]

    def __setitem__(self, index, shipment):
        """Indexer setter: replace the shipment at index, and do nothing if the index is invalid."""
        if not isinstance(index, int) or index < 0 or index >= DeliveryCenter.CAPACITY:
            return
        self._shipments[index] = shipment

    def add_shipment(self, shipment):
        """Add the shipment to the first available position.
        Returns True if it was added, or False if the delivery center is full."""
        for index in range(DeliveryCenter.CAPACITY):
            if self._shipments[index] is None:
                self._shipments[index] = shipment
                return True
        return False

    def remove_shipment(self, tracking_code):
        """Remove the shipment with this tracking code.
        Returns True if a shipment was removed, or False if no shipment matched."""
        index = self._find_index(tracking_code)
        if index is None:
            return False
        self._shipments[index] = None
        return True

    def find_shipment(self, tracking_code):
        """Return the shipment with this tracking code, or None if it is not found."""
        index = self._find_index(tracking_code)
        if index is None:
            return None
        return self._shipments[index]

    def print_all_shipments(self):
        """Print the center name, then every shipment it holds."""
        print("=" * 41)
        print(f"Delivery Center : {self._center_name}")
        print("=" * 41)

        printed = 0
        for index in range(DeliveryCenter.CAPACITY):
            shipment = self._shipments[index]
            if shipment is None:
                continue
            if printed > 0:
                print("-" * 41)
                print()
            print(shipment.TYPE_NAME)
            print()
            shipment.print_shipment()
            print()
            printed += 1

        if printed == 0:
            print("No shipments in this center.")

    def _find_index(self, tracking_code):
        """Return the position of the shipment with this tracking code, or None."""
        if not isinstance(tracking_code, str):
            return None
        wanted = tracking_code.strip().lower()
        for index in range(DeliveryCenter.CAPACITY):
            shipment = self._shipments[index]
            if shipment is not None and shipment.tracking_code.lower() == wanted:
                return index
        return None

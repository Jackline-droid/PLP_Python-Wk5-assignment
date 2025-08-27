"""
Activity 1: Smartphone Class with Inheritance
"""

class Smartphone:
    """
    Represents a smartphone with basic attributes and methods.
    """

    def __init__(self, brand: str, model: str, storage: int) -> None:
        """
        Initialize a Smartphone instance.

        Args:
            brand (str): The smartphone brand.
            model (str): The smartphone model.
            storage (int): Storage capacity in GB.
        """
        self.brand: str = brand
        self.model: str = model
        self.storage: int = storage
        self.battery: int = 100  # battery percentage

    def call(self, contact: str) -> None:
        """
        Simulates making a call.

        Args:
            contact (str): The contact name to call.
        """
        print(f"📞 Calling {contact} from {self.brand} {self.model}...")

    def charge(self) -> None:
        """
        Charges the battery to 100%.
        """
        self.battery = 100
        print(f"🔋 {self.brand} {self.model} is now fully charged!")

    def __str__(self) -> str:
        """
        Returns a string representation of the smartphone.
        """
        return f"{self.brand} {self.model} ({self.storage}GB, Battery: {self.battery}%)"


class SmartphoneWithStylus(Smartphone):
    """
    Represents a smartphone that includes a stylus.
    """

    def __init__(self, brand: str, model: str, storage: int, stylus: bool = True) -> None:
        """
        Initialize a SmartphoneWithStylus instance.

        Args:
            brand (str): The smartphone brand.
            model (str): The smartphone model.
            storage (int): Storage capacity in GB.
            stylus (bool): Whether the phone has a stylus. Defaults to True.
        """
        super().__init__(brand, model, storage)
        self.stylus: bool = stylus

    def draw(self) -> None:
        """
        Simulates drawing with the stylus.
        """
        if self.stylus:
            print(f"✏️ Drawing on {self.brand} {self.model} using the stylus...")
        else:
            print(f"⚠️ {self.brand} {self.model} has no stylus available.")


if __name__ == "__main__":
    phone1 = Smartphone("Apple", "iPhone 15", 256)
    phone2 = SmartphoneWithStylus("Samsung", "Galaxy Note 20", 512)

    print(phone1)
    phone1.call("Alice")
    phone1.charge()

    print(phone2)
    phone2.call("Bob")
    phone2.draw()

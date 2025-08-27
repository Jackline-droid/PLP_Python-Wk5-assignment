"""
Polymorphism Challenge 🎭
This program demonstrates polymorphism in Python
using vehicles with different implementations of the move() method.
"""

from abc import ABC, abstractmethod


class Vehicle(ABC):
    """
    Abstract base class representing a vehicle.
    Subclasses must implement the move() method.
    """

    @abstractmethod
    def move(self) -> None:
        """Abstract method for vehicle movement."""
        raise NotImplementedError("Subclasses must implement move()")


class Car(Vehicle):
    """Car implementation of Vehicle."""

    def move(self) -> None:
        print("🚗 The car is driving on the road!")


class Plane(Vehicle):
    """Plane implementation of Vehicle."""

    def move(self) -> None:
        print("✈️ The plane is flying in the sky!")


class Boat(Vehicle):
    """Boat implementation of Vehicle."""

    def move(self) -> None:
        print("🚤 The boat is sailing on the water!")


def main() -> None:
    """Main function demonstrating polymorphism."""
    vehicles: list[Vehicle] = [Car(), Plane(), Boat()]

    for vehicle in vehicles:
        vehicle.move()


if __name__ == "__main__":
    main()

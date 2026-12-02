class GardenError(Exception):
    def __init__(self, message: str = "Unknown garden error") -> None:
        super().__init__(message)


class PlantError(GardenError):
    def __init__(self, message: str = "Unknown plant error") -> None:
        super().__init__(message)


class WaterError(GardenError):
    def __init__(self, message: str = "Unknown water error") -> None:
        super().__init__(message)


def plant_raise() -> None:
    raise PlantError("The tomato plant is wilting!")


def water_raise() -> None:
    raise WaterError("Not enough water in the tank!")


def test_custom_error() -> None:
    print("=== Custom Garden Errors Demo ===")
    print()
    print("Testing PlantError...")
    try:
        plant_raise()
    except PlantError as e:
        print("Caught PlantError:", e)
    print()
    print("Testing WaterError...")
    try:
        water_raise()
    except WaterError as e:
        print("Caught WaterError:", e)
    print()
    print("Testing catching all garden errors...")
    try:
        plant_raise()
    except GardenError as e:
        print("Caught GardenError:", e)
    try:
        water_raise()
    except GardenError as e:
        print("Caught GardenError:", e)

    print()
    print("All custom error types work correctly!")


if __name__ == "__main__":
    test_custom_error()

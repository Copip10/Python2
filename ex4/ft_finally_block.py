class PlantError(Exception):
    def __init__(self, message="Unknown plant error") -> None:
        super().__init__(message)




def water_plant(plant_name: str) -> None:
    if str.capitalize(plant_name) == plant_name:
        print(f"Watering {plant_name}: [OK]")
    else:
        raise PlantError(f"Invalid plant name to water: '{plant_name}'")
        



def test_watering_system(plants: list) -> None:
    print("Opening watering system")
    i: int = 0
    
    try:
        while (i < len(plants)):
            water_plant(plants[i])
            i+= 1
    except PlantError as e:
        print(f"Caught PlantError: {e}")
        print("..ending tests and returning to main")
    finally:
        print("Closing watering system\n")
        

def main() -> None:

    print("=== Garden Watering System ===\n")
    plants = ["Tomato", "Lettuce", "Carrots"]
    plants2 = ["Tomato", "lettuce", "Carrots"]

    print("Testing valid plants...")
    test_watering_system(plants)
    print("Testing invalid plants...")
    test_watering_system(plants2)
    print("Cleanup always happens, even with errors!")

if __name__ == "__main__":
    main()
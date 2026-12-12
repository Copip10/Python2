from typing import Any


def garden_operations(data: int) -> None:
    if data == 0:
        int('abc')
    if data == 1:
        10 / 0
    if data == 2:
        open("xej/jdejjsucdheuduejduejdeujzio/nxdejdidejudjeujeddszzaassaeaeu")
    if data == 3:
        text: Any = "aj"
        text + 10


def test_error_types() -> None:
    print("=== Garden Errror Types Demo ===")

    for data in range(5):
        print(f"Testing operation {data} ...")
        try:
            garden_operations(data)
            print("Operation completed successfully")
        except ValueError as e:
            print(f"Caught ValueError: {e}")
        except ZeroDivisionError as e:
            print(f"Caught ZeroDivisionError: {e}")
        except FileNotFoundError as e:
            print(f"Caught FileNotFoundError: {e}")
        except TypeError as e:
            print(f"Caught TypeError: {e}")

    print("\nAll tests completed - program didn't crash!")


if __name__ == "__main__":
    test_error_types()

def garden_operations(op_number: int) -> None:
    if op_number == 0:
        int("abc")
    elif op_number == 1:
        10 / 0
    elif op_number == 2:
        open("/non/existent/file")
    elif op_number == 3:
        age = 25
        print("ฉันอายุ " + age + " ปี")


def test_error_types() -> None:
    print("=== Garden Error Types Demo ===")
    for n in range(0, 5):
        print(f"Testing operation {n}...")
        try:
            garden_operations(n)
            print("Operation completed successfully")
        except ValueError as e:
            print("Caught ValueError:", e)
        except ZeroDivisionError as e:
            print("Caught ZeroDivisionError:", e)
        except FileNotFoundError as e:
            print("Caught FileNotFoundError:", e)
        except TypeError as e:
            print("Caught TypeError:", e)

    print()
    print("Testing multiple errors together...")
    for n in range(0, 5):
        try:
            garden_operations(n)
        except (
            ValueError,
            ZeroDivisionError,
            FileNotFoundError,
            TypeError
        ) as e:
            print("Caught an error:", e)

    print()
    print("All error types tested successfully!")


if __name__ == "__main__":
    test_error_types()

def input_temperature(temp_str: str) -> int:
    temp = int(temp_str)
    return temp


def test_temperature() -> None:
    temp = ["25", "abc", "-40", "xyz"]
    print("=== Garden Temperature ===")
    print()

    for t in temp:
        print(f"Input data is '{t}'")
        try:
            check_temp = input_temperature(t)
            print(f"Temperature is now {check_temp}°C")
        except ValueError as e:
            print("Caught input_temperature error: ", e)
        print()

    print("All tests completed - program didn't crash!")


if __name__ == "__main__":
    test_temperature()

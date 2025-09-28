def add(numbers: str) -> int:
    if numbers is None or numbers == "":
        return 0
    if "," not in numbers and "\n" not in numbers:
        return int(numbers)

    # treat newline as comma
    normalized = numbers.replace("\n", ",")
    parts = [p for p in normalized.split(",") if p != ""]
    return sum(int(p) for p in parts)

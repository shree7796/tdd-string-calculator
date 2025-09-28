def add(numbers: str) -> int:
    if numbers is None or numbers == "":
        return 0
    if "," not in numbers and "\n" not in numbers:
        return int(numbers)

    # simple comma split (handles any number of comma-separated values)
    parts = [p for p in numbers.split(",") if p != ""]
    return sum(int(p) for p in parts)

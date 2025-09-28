def add(numbers: str) -> int:
    if numbers is None or numbers == "":
        return 0

    # handle custom delimiter header //;\n...
    if numbers.startswith("//"):
        header, rest = numbers.split("\n", 1)
        delim = header[2:]
        parts = [p for p in rest.split(delim) if p != ""]
        return sum(int(p) for p in parts)

    # otherwise treat newline as comma and split by comma
    if "," not in numbers and "\n" not in numbers:
        return int(numbers)

    normalized = numbers.replace("\n", ",")
    parts = [p for p in normalized.split(",") if p != ""]
    return sum(int(p) for p in parts)

def add(numbers: str) -> int:
    if numbers is None or numbers == "":
        return 0
    
    # if there are no delimiters, assume single number
    if "," not in numbers and "\n" not in numbers:
        return int(numbers)
    raise NotImplementedError("not implemented")

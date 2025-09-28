def _split_and_normalize(numbers: str):
    # returns list of string tokens and a flag whether custom delimiter was used
    if numbers.startswith("//"):
        header, rest = numbers.split("\n", 1)
        delim = header[2:]
        return [p for p in rest.split(delim)], True
    normalized = numbers.replace("\n", ",")
    return [p for p in normalized.split(",")], False

def add(numbers: str) -> int:
    if numbers is None or numbers == "":
        return 0

    # single number quick path — but ensure negatives raise
    if "," not in numbers and "\n" not in numbers and not numbers.startswith("//"):
        n = int(numbers)
        if n < 0:
            raise ValueError("negative numbers not allowed " + str(n))
        if n > 1000:   # ✅ ignore numbers greater than 1000
            return 0
        return n

    tokens, _ = _split_and_normalize(numbers)
    nums = []
    negatives = []
    for tok in tokens:
        tok = tok.strip()
        if tok == "":
            continue
        n = int(tok)
        if n < 0:
            negatives.append(n)
        elif n <= 1000:   # ✅ ignore >1000
            nums.append(n)

    if negatives:
        raise ValueError("negative numbers not allowed " + ",".join(map(str, negatives)))

    return sum(nums)

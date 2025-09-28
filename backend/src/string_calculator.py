def _split_and_normalize(numbers: str):
    if numbers.startswith("//"):
        header, rest = numbers.split("\n", 1)
        delim = header[2:]
        return [p for p in rest.split(delim)]
    normalized = numbers.replace("\n", ",")
    return [p for p in normalized.split(",")]

def add(numbers: str) -> int:
    if numbers is None or numbers == "":
        return 0

    tokens = _split_and_normalize(numbers)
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

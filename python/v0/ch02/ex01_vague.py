"""What came back for: 'split a stair into flights of 16 risers'."""


def flights(risers: int) -> list[int]:
    result = []
    while risers > 16:
        result.append(16)
        risers -= 16
    result.append(risers)
    return result


for n in (16, 18, 34):
    print(n, "risers:", flights(n))

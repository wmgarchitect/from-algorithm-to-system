"""By hand: predict every printed line before you run this."""


def check(value):
    try:
        number = int(value)
        if number < 0:
            raise ValueError("negative")
    except ValueError as err:
        print("except", err)
        return "bad"
    else:
        print("else", number)
        return "good"
    finally:
        print("finally", value)


print(check("12"))
print(check("-3"))
print(check("x"))
try:
    check(None)
except TypeError:
    print("TypeError reached the caller")

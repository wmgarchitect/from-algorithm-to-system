"""Room areas; run this file to see a small demonstration."""


def area_m2(width_m, depth_m):
    return round(width_m * depth_m, 2)


def main():
    print("demo:", area_m2(4.2, 5.0))


print("areas: __name__ is", repr(__name__))

if __name__ == "__main__":
    main()

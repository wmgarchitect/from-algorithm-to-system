"""Selection sort on five room areas, pass by pass."""

areas = [18.5, 9.0, 24.0, 6.5, 12.0]
comparisons = 0
for start in range(len(areas) - 1):
    smallest = start
    for i in range(start + 1, len(areas)):
        comparisons += 1
        if areas[i] < areas[smallest]:
            smallest = i
    areas[start], areas[smallest] = areas[smallest], areas[start]
    print(f"pass {start + 1}: {areas}")
print("comparisons:", comparisons)

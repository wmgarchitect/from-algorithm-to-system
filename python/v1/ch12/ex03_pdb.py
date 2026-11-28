"""A breakpoint stops the program and opens the debugger."""


def storey_heights(elevations):
    heights = []
    for i in range(1, len(elevations) - 1):
        breakpoint()
        heights.append(elevations[i] - elevations[i - 1])
    return heights


print(storey_heights([0, 3200, 6400, 9600]))

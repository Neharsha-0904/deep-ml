def top_three_largest(values):
    # values: list of numbers
    # return the three largest values in descending order
    values.sort()

    return values[-1:-4:-1]
    pass
def fmap(x, in_min, in_max, out_min, out_max):
    """
    Given a set of ranges, remap x to a new set of ranges.

    Converted to Python from Arduino's Map() function.
    """
    return (x - in_min) * (out_max - out_min) / (in_max - in_min) + out_min

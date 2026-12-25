#!/usr/bin/env python3
"""tyrekm: distance a tyre has left before replacement."""
import sys
from math import ceil


def calc(a, b):
    """Arguments: tread_mm, wear_mm_per_10000km."""
    return max(0,round((a-1.6)/b*10000))


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit("usage: tyrekm.py tread_mm wear_mm_per_10000km")
    values = [float(x) for x in sys.argv[1:]]
    print(calc(*values), "km")

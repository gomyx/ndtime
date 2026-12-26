#!/usr/bin/env python3
"""ndtime: shutter time needed behind a neutral density filter."""
import sys


def calc(base_seconds, stops):
    """ndtime takes base_seconds, stops."""
    return round(base_seconds*2**stops, 3)


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit("usage: ndtime.py base_seconds stops")
    ndtime_in = [float(x) for x in sys.argv[1:]]
    print(calc(*ndtime_in), "seconds of exposure")

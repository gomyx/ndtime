# ndtime

Clock page CLK2612260030A, published 2026-12-26 00:30 UTC.

Moving water turns to silk somewhere past half a second.

`ndtime` is a tiny tool that reports the shutter time needed behind a neutral density filter and then exits.

## Usage

Try `ndtime` with a typical set of inputs:

```sh
python3 ndtime.py 0.0167 8
```

`ndtime` prints:

```
4.275 seconds of exposure
```

Inputs for `ndtime` are positional: base_seconds, stops.

## About the numbers

Each stop doubles the time. Strong filters often differ from their label by a fraction of a stop, so check a test frame.

## Session transcript

The `ndtime` grid again, as commands you can paste.

```console
$ python3 ndtime.py 0.001 3
0.008 seconds of exposure
$ python3 ndtime.py 0.001 6
0.064 seconds of exposure
$ python3 ndtime.py 0.001 8
0.256 seconds of exposure
$ python3 ndtime.py 0.001 10
1.024 seconds of exposure
$ python3 ndtime.py 0.001 15
32.768 seconds of exposure
$ python3 ndtime.py 0.004 3
0.032 seconds of exposure
$ python3 ndtime.py 0.004 6
0.256 seconds of exposure
$ python3 ndtime.py 0.004 8
1.024 seconds of exposure
$ python3 ndtime.py 0.004 10
4.096 seconds of exposure
$ python3 ndtime.py 0.004 15
131.072 seconds of exposure
$ python3 ndtime.py 0.0167 3
0.134 seconds of exposure
$ python3 ndtime.py 0.0167 6
1.069 seconds of exposure
$ python3 ndtime.py 0.0167 8
4.275 seconds of exposure
$ python3 ndtime.py 0.0167 10
17.101 seconds of exposure
$ python3 ndtime.py 0.0167 15
547.226 seconds of exposure
$ python3 ndtime.py 0.125 3
1.0 seconds of exposure
$ python3 ndtime.py 0.125 6
8.0 seconds of exposure
$ python3 ndtime.py 0.125 8
32.0 seconds of exposure
$ python3 ndtime.py 0.125 10
128.0 seconds of exposure
$ python3 ndtime.py 0.125 15
4096.0 seconds of exposure
$ python3 ndtime.py 0.5 3
4.0 seconds of exposure
$ python3 ndtime.py 0.5 6
32.0 seconds of exposure
$ python3 ndtime.py 0.5 8
128.0 seconds of exposure
$ python3 ndtime.py 0.5 10
512.0 seconds of exposure
$ python3 ndtime.py 0.5 15
16384.0 seconds of exposure
```

## Examples

A grid of answers produced by running `ndtime`.

| base_seconds | stops | ndtime says |
|---|---|---|
| 0.001 | 3 | 0.008 seconds of exposure |
| 0.001 | 6 | 0.064 seconds of exposure |
| 0.001 | 8 | 0.256 seconds of exposure |
| 0.001 | 10 | 1.024 seconds of exposure |
| 0.001 | 15 | 32.768 seconds of exposure |
| 0.004 | 3 | 0.032 seconds of exposure |
| 0.004 | 6 | 0.256 seconds of exposure |
| 0.004 | 8 | 1.024 seconds of exposure |
| 0.004 | 10 | 4.096 seconds of exposure |
| 0.004 | 15 | 131.072 seconds of exposure |
| 0.0167 | 3 | 0.134 seconds of exposure |
| 0.0167 | 6 | 1.069 seconds of exposure |
| 0.0167 | 8 | 4.275 seconds of exposure |
| 0.0167 | 10 | 17.101 seconds of exposure |
| 0.0167 | 15 | 547.226 seconds of exposure |
| 0.125 | 3 | 1.0 seconds of exposure |
| 0.125 | 6 | 8.0 seconds of exposure |
| 0.125 | 8 | 32.0 seconds of exposure |
| 0.125 | 10 | 128.0 seconds of exposure |
| 0.125 | 15 | 4096.0 seconds of exposure |
| 0.5 | 3 | 4.0 seconds of exposure |
| 0.5 | 6 | 32.0 seconds of exposure |
| 0.5 | 8 | 128.0 seconds of exposure |
| 0.5 | 10 | 512.0 seconds of exposure |
| 0.5 | 15 | 16384.0 seconds of exposure |

## The whole file

All of `ndtime.py`, ready to copy:

```python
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
```
## As a module

`calc` in `ndtime.py` returns the bare number, so other code can use it:

```python
>>> from ndtime import calc
>>> calc(0.0167, 8.0)
4.275
```

## Behaviour

Expect a single line of output from `ndtime`. It touches no files and stays offline. Missing or extra inputs end with a usage message, and non numeric text fails with ValueError.


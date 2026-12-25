# tyrekm

Clock page CLK2612252200A, published 2026-12-25 22:00 UTC.

tyrekm is one small Python file that works out the distance a tyre has left before replacement. It needs Python 3 and nothing else.

## Errors

The script takes positional arguments only and prints a single line. It reads no files, opens no network connection and writes nothing to disk. With the wrong number of arguments it prints a usage line and exits with an error, and text that is not a number stops it with a Python ValueError.

## Usage

```sh
python3 tyrekm.py 4 1
```

Output:

```
24000 km
```

The arguments, in order, are tread_mm, wear_mm_per_10000km. All of them are plain numbers.

## Terminal session

The same calls as typed in a terminal:

```console
$ python3 tyrekm.py 2 0.5
8000 km
$ python3 tyrekm.py 2 0.8
5000 km
$ python3 tyrekm.py 2 1
4000 km
$ python3 tyrekm.py 2 1.2
3333 km
$ python3 tyrekm.py 2 1.5
2667 km
$ python3 tyrekm.py 3 0.5
28000 km
$ python3 tyrekm.py 3 0.8
17500 km
$ python3 tyrekm.py 3 1
14000 km
$ python3 tyrekm.py 3 1.2
11667 km
$ python3 tyrekm.py 3 1.5
9333 km
$ python3 tyrekm.py 4 0.5
48000 km
$ python3 tyrekm.py 4 0.8
30000 km
$ python3 tyrekm.py 4 1
24000 km
$ python3 tyrekm.py 4 1.2
20000 km
$ python3 tyrekm.py 4 1.5
16000 km
$ python3 tyrekm.py 5 0.5
68000 km
$ python3 tyrekm.py 5 0.8
42500 km
$ python3 tyrekm.py 5 1
34000 km
$ python3 tyrekm.py 5 1.2
28333 km
$ python3 tyrekm.py 5 1.5
22667 km
$ python3 tyrekm.py 6 0.5
88000 km
$ python3 tyrekm.py 6 0.8
55000 km
$ python3 tyrekm.py 6 1
44000 km
$ python3 tyrekm.py 6 1.2
36667 km
$ python3 tyrekm.py 6 1.5
29333 km
$ python3 tyrekm.py 8 0.5
128000 km
$ python3 tyrekm.py 8 0.8
80000 km
$ python3 tyrekm.py 8 1
64000 km
$ python3 tyrekm.py 8 1.2
53333 km
$ python3 tyrekm.py 8 1.5
42667 km
```

## About the numbers

The legal minimum of 1.6 millimetres is assumed. Check across the whole width, since uneven wear ends a tyre early.

## As a module

```python
>>> from tyrekm import calc
>>> calc(4, 1)
'24000'
```

## Source

```python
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
```
## Worked values

Every row below was printed by the script itself.

| tread_mm | wear_mm_per_10000km | result |
|---|---|---|
| 2 | 0.5 | 8000 km |
| 2 | 0.8 | 5000 km |
| 2 | 1 | 4000 km |
| 2 | 1.2 | 3333 km |
| 2 | 1.5 | 2667 km |
| 3 | 0.5 | 28000 km |
| 3 | 0.8 | 17500 km |
| 3 | 1 | 14000 km |
| 3 | 1.2 | 11667 km |
| 3 | 1.5 | 9333 km |
| 4 | 0.5 | 48000 km |
| 4 | 0.8 | 30000 km |
| 4 | 1 | 24000 km |
| 4 | 1.2 | 20000 km |
| 4 | 1.5 | 16000 km |
| 5 | 0.5 | 68000 km |
| 5 | 0.8 | 42500 km |
| 5 | 1 | 34000 km |
| 5 | 1.2 | 28333 km |
| 5 | 1.5 | 22667 km |
| 6 | 0.5 | 88000 km |
| 6 | 0.8 | 55000 km |
| 6 | 1 | 44000 km |
| 6 | 1.2 | 36667 km |
| 6 | 1.5 | 29333 km |
| 8 | 0.5 | 128000 km |
| 8 | 0.8 | 80000 km |
| 8 | 1 | 64000 km |
| 8 | 1.2 | 53333 km |
| 8 | 1.5 | 42667 km |


"""Sum of squares of the even integers on the input line.

The grader hands this program one test as a file: the line sits in the
single ``*.in`` file of the input directory (``MAKEFUN_INPUT_DIR``, else
``/input``) and the answer belongs in the matching ``*.out`` file of the
output directory (``MAKEFUN_OUTPUT_DIR``, else ``/output``).  When no
input file is present the program falls back to standard input/output,
which keeps it usable by hand.

Odd integers are skipped from their last digit alone, so a 1,000-digit
odd value is never converted.  Even values go through ``int`` and exact
big-integer arithmetic, so squares far beyond 64 bits stay exact.
"""

import os
import sys

# Inputs may hold integers of up to 1,000 digits and the answer about
# twice that; lift the conversion cap well past both so a larger value
# can never crash the run.
sys.set_int_max_str_digits(1000000)

_EVEN_LAST_DIGITS = frozenset(b"02468")
_BOM = b"\xef\xbb\xbf"


def even_square_sum(data):
    """Return the sum of squares of the even integers in ``data``.

    ``data`` is raw bytes holding whitespace-separated decimal integers
    (an optional sign, then digits).  Empty or whitespace-only input
    sums to zero.
    """
    if data.startswith(_BOM):
        data = data[len(_BOM):]
    total = 0
    # Short even tokens repeat often in the large tests; caching their
    # squares trades one dict lookup for a conversion and a multiply.
    # Long tokens are left uncached so hashing them never costs more
    # than the conversion it would save.
    squares = {}
    for token in data.split():
        if token[-1] not in _EVEN_LAST_DIGITS:
            continue
        if len(token) <= 24:
            square = squares.get(token)
            if square is None:
                value = int(token)
                square = value * value
                squares[token] = square
            total += square
        else:
            value = int(token)
            total += value * value
    return total


def _input_file():
    """Return (path, stem) of the grader's input file, or (None, None)."""
    directory = os.environ.get("MAKEFUN_INPUT_DIR") or "/input"
    try:
        names = sorted(os.listdir(directory))
    except OSError:
        return None, None
    for name in names:
        if name.endswith(".in"):
            return os.path.join(directory, name), name[:-3]
    return None, None


def main():
    path, stem = _input_file()
    if path is None:
        data = sys.stdin.buffer.read()
        answer = str(even_square_sum(data)) + "\n"
        sys.stdout.write(answer)
        return
    with open(path, "rb") as handle:
        data = handle.read()
    answer = str(even_square_sum(data)) + "\n"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, stem + ".out"), "w") as handle:
        handle.write(answer)


if __name__ == "__main__":
    main()

"""zscore

Features on different scales drown each other. zscore uses the population mean and standard deviation.

Standard library only. No network calls.
"""
import math

import sys

def zscore(xs, sample=False):
    if len(xs) < 2:
        raise ValueError("need at least 2")
    mu = sum(xs) / len(xs)
    denom = (len(xs) - 1) if sample else len(xs)
    var = sum((x - mu) ** 2 for x in xs) / denom
    sd = math.sqrt(var)
    if sd == 0:
        raise ValueError("zero variance")
    return [(x - mu) / sd for x in xs]

def main():
    if len(sys.argv) > 1:
        try:
            xs = [float(a) for a in sys.argv[1:]]
            print(zscore(xs))
        except (ValueError, IndexError):
            sys.stderr.write("usage: python zscore.py NUMBER ...\n")
            raise SystemExit(2)
        return

    print(zscore([1.0, 2.0, 3.0]))



if __name__ == "__main__":
    main()

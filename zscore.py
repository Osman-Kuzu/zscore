"""zscore

Features on different scales drown each other. zscore uses the population mean and standard deviation.

Standard library only. No network calls.
"""
import math

def zscore(xs):
    if len(xs) < 2:
        raise ValueError("need at least 2")
    mu = sum(xs) / len(xs)
    var = sum((x - mu) ** 2 for x in xs) / len(xs)
    sd = math.sqrt(var)
    if sd == 0:
        raise ValueError("zero variance")
    return [(x - mu) / sd for x in xs]

def main():
    print(zscore([1.0, 2.0, 3.0]))


if __name__ == "__main__":
    main()

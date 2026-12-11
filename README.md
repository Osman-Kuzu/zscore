# zscore

Z-score with the population mean and standard deviation. Divide by `n`, not `n - 1`.

```python
import zscore

zscore.zscore([1.0, 2.0, 3.0])
# [-1.224744871391589, 0.0, 1.224744871391589]
```

`python zscore.py` prints that list. The middle value is exactly `0` because `2` is the mean.

## What it does

`(x - mean) / sd` for each element. The output has mean 0. A series shorter than 2, or a series whose values are all equal, raises `ValueError`.

## Run the tests

```
python -m unittest test_zscore.py
```

The test checks the mean of the output, the sign of the ends, and the flat-series error. It does not pin the exact `±1.2247` digits.

## Limits

One series. No sample standard deviation (`ddof=1`) and no per-column scoring of a table. Both are unchecked in `ROADMAP.md`. Standard library only.

MIT.
## Arguments

```
python zscore.py 1 2 3
```

```
[-1.224744871391589, 0.0, 1.224744871391589]
```

That is the population form, divide by `n`. No arguments still prints the example above.

`zscore(xs, sample=True)` divides by `n - 1`. On `1, 2, 3` that is `[-1.0, 0.0, 1.0]`.

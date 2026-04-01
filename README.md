# integrate

Enter a function of variable `x` that you would like to integrate (for example `"x*sin(x)**4"`), then enter the lower and upper limits (for example `0 1`).

Because this integral is computed numerically, provide how many intervals should divide the original interval (for example `100`). If omitted, the program defaults to `10` intervals.

The integration is done using the trapezoidal rule.

## Usage

```bash
python3 trapezoid_approx.py "x*sin(x)**4" 0 1 100
```

If `n` is omitted:

```bash
python3 trapezoid_approx.py "x*sin(x)**4" 0 1
```

The expression can use `x`, `abs`, and standard functions/constants from `math` (for example `sin`, `cos`, `sqrt`, `pi`, `e`).

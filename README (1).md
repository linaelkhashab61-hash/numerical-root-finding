# Numerical Root-Finding Calculator

A desktop GUI in Python that solves non-linear equations with three classical iterative methods, and prints every iteration so the answer can be checked by hand.

I built it for my Numerical Methods course in the second year of my AI degree, because doing the iterations on paper meant I could not see where a method was going wrong until the end.

## Methods

| Method | Update rule | What it needs |
| --- | --- | --- |
| Newton-Raphson | `x(n+1) = x(n) - f(x)/f'(x)` | the derivative, and a starting guess |
| Fixed Point Iteration | `x(n+1) = g(x(n))` | the equation rearranged as `x = g(x)` |
| Bisection | repeatedly halves a bracket `[a, b]` where `f` changes sign | an interval with opposite signs at the ends |

## What it shows

- Every iteration in a table: the current value, `f(x)`, `f'(x)` where it applies, the next value, and the error.
- The final root, the residual `|f(x)|`, and how many iterations it took.
- Whether the method converged or not, rather than silently printing a number that is not a root.
- A "Solve All Four" button that runs every equation with Newton-Raphson so the methods can be compared side by side.

## Stopping rule

A run stops when both the step size and the residual are below the tolerance, so it does not stop early just because two consecutive values happen to be close. Tolerance is editable in the interface and defaults to `1e-10`, with a hard cap of 500 iterations.

## Equations it ships with

| Equation | Starting guess | Notes |
| --- | --- | --- |
| `x - cos(x) = 0` | 0.5 | bracketed on `[0, 1]` for bisection |
| `x^3 - x^2 - x + 1 = 0` | 1.2 | has a repeated root at `x = 1` |
| `x^3 + x^2 + x - 3 = 0` | 1.2 | fixed-point form `g(x) = x - (x^3 + x^2 + x - 3)/6` |
| `x^3 - 5x + 3 = 0` | 0.5 | bracketed on `[0, 1]` for bisection |

## How to run

Python 3 is the only requirement. The interface uses `tkinter`, which ships with the standard Python installer on Windows and macOS. On Linux you may need to install it separately:

```bash
sudo apt install python3-tk
```

Then:

```bash
python main.py
```

No third-party packages, no build step.

## Screenshots

_Add a screenshot of the interface here once the repository is public._

## What I learned

- Convergence checks matter more than the update formula. An early version stopped when two values were close, which reported a converged answer for a method that was still moving.
- Newton-Raphson fails quietly when the derivative is near zero, so the code checks the derivative and reports a clear error instead of dividing by it.
- Fixed-point iteration only converges for some rearrangements of the same equation, which is why `g(x)` is defined per equation rather than derived automatically.

## Possible next steps

- Let the user type their own `f(x)`, `f'(x)` and `g(x)` instead of choosing from a fixed list.
- Plot the iterations on the curve so the convergence is visible.
- Add the secant and false-position methods.

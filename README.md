# Square Root Approximation Methods

A comprehensive comparison of five different numerical methods for computing square roots, specifically evaluating √2 and √5. This project implements and benchmarks each method's performance in terms of accuracy and runtime.

## Methods Implemented

1. **Newton–Raphson Method**
   - Fastest convergence
   - Excellent accuracy (machine precision)
   - Very few iterations needed (~5 iterations)

2. **Binary Search**
   - Steady and reliable
   - Good accuracy (~1e-11 error)
   - Moderate iterations (~30-32 iterations)

3. **Continued Fractions**
   - Excellent accuracy for specific numbers (√2, √5)
   - Uses known periodic patterns
   - Falls back to Newton-Raphson for general cases

4. **Taylor Expansion**
   - Binomial series expansion around x=1
   - Good accuracy with proper normalization
   - Handles values far from 1 via normalization

5. **Monte Carlo Geometric Method**
   - Probabilistic approach using geometric interpretation
   - Slower but demonstrates stochastic methods
   - Requires many samples for reasonable accuracy

## Features

- ✅ Implementation of all five methods
- ✅ Runtime vs accuracy comparison
- ✅ Comprehensive testing for √2 and √5
- ✅ Edge case handling (n=0, n=1, n<1, etc.)
- ✅ Detailed benchmarking with multiple runs
- ✅ Clear visualization of results

## Installation

No external dependencies required! Uses only Python standard library:

- `math` - Mathematical functions
- `random` - Random number generation (for Monte Carlo)
- `time` - Runtime measurement

Python 3.6+ recommended.

## Usage

### Basic Usage

```python
from square_root_methods import *

# Compute √2 using different methods
result_newton, iters = newton_raphson(2)
result_binary, iters = binary_search(2)
result_cf, iters = continued_fractions(2)
result_taylor, iters = taylor_expansion(2)
result_mc, iters = monte_carlo_geometric(2, samples=1000000)

print(f"Newton–Raphson: {result_newton}")
print(f"Binary Search: {result_binary}")
print(f"Continued Fractions: {result_cf}")
print(f"Taylor Expansion: {result_taylor}")
print(f"Monte Carlo: {result_mc}")
```

### Run Comparison

```bash
# Quick comparison
python square_root_methods.py

# Detailed comparison with statistics
python comparison.py
```

## Results

### Performance Summary for √2 (True value: 1.414213562373095)

| Method | Approximation | Error | Runtime (s) | Iterations |
|--------|--------------|-------|-------------|------------|
| **Newton–Raphson** | 1.414213562373095 | 2.22e-16 | ~0.000008 | 5 |
| **Binary Search** | 1.414213562384248 | 1.12e-11 | ~0.000014 | 30 |
| **Continued Fractions** | 1.414213562373095 | 0.00e+00 | ~0.000015 | 100 |
| **Taylor Expansion** | 1.414213562373096 | 1.11e-15 | ~0.000017 | 41 |
| **Monte Carlo** | ~1.414344000 | ~1.30e-04 | ~0.50 | 1,000,000 |

### Performance Summary for √5 (True value: 2.236067977499790)

| Method | Approximation | Error | Runtime (s) | Iterations |
|--------|--------------|-------|-------------|------------|
| **Newton–Raphson** | 2.236067977499790 | 0.00e+00 | ~0.000004 | 5 |
| **Binary Search** | 2.236067977501079 | 1.29e-12 | ~0.000012 | 32 |
| **Continued Fractions** | 2.236067977499790 | 0.00e+00 | ~0.000013 | 100 |
| **Taylor Expansion** | 2.236067977499790 | 4.44e-16 | ~0.000008 | 21 |
| **Monte Carlo** | ~2.236400000 | ~3.32e-04 | ~0.46 | 1,000,000 |

## Key Observations

1. **Newton–Raphson**: Best overall method - fastest convergence with excellent accuracy
2. **Binary Search**: Most predictable - steady performance, good for educational purposes
3. **Continued Fractions**: Perfect accuracy for √2 and √5 due to known patterns
4. **Taylor Expansion**: Requires careful normalization but achieves near-machine precision
5. **Monte Carlo**: Demonstrates probabilistic methods but is slowest with lower accuracy

## Mathematical Background

### Newton–Raphson Method
```
x_{n+1} = (x_n + n/x_n) / 2
```
Quadratic convergence, typically converges in ~5 iterations.

### Binary Search
Search in the interval [0, n] (or [0, 1] for n<1), comparing x² with n.

### Continued Fractions
For √2: `[1; 2, 2, 2, ...]`  
For √5: `[2; 4, 4, 4, ...]`

### Taylor Expansion
Uses binomial series: `√(1+x) = Σ C(1/2, k) · x^k`  
Normalizes input to ensure |x| < 0.5 for fast convergence.

### Monte Carlo Geometric
Samples uniformly from [0, M] where M ≥ √n, estimating:
```
√n ≈ M · (count of samples where x² ≤ n) / total_samples
```

## File Structure

```
approximatesquareroots/
├── square_root_methods.py  # Main implementation of all methods
├── comparison.py            # Detailed comparison and benchmarking
└── README.md               # This file
```

## Contributing

Feel free to submit issues, fork the repository, or add improvements to the methods!

## License

This project is open source and available for educational purposes.


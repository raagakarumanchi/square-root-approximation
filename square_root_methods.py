"""
Square Root Approximation Methods

Implements multiple methods to approximate √2 and √5:
1. Newton–Raphson method
2. Binary search
3. Continued fractions
4. Taylor expansion
5. Monte Carlo geometric method
"""

import math
import random
import time
from typing import Callable, Tuple


def newton_raphson(n: float, tolerance: float = 1e-10, max_iterations: int = 1000) -> Tuple[float, int]:
    """
    Approximate square root using Newton–Raphson method.
    
    Formula: x_{n+1} = (x_n + n/x_n) / 2
    
    Args:
        n: Number to find square root of
        tolerance: Convergence tolerance
        max_iterations: Maximum number of iterations
        
    Returns:
        Tuple of (approximation, number of iterations)
    """
    if n < 0:
        raise ValueError("Cannot compute square root of negative number")
    if n == 0:
        return 0.0, 0
    
    # Initial guess
    x = n / 2.0
    iterations = 0
    
    for _ in range(max_iterations):
        iterations += 1
        x_new = (x + n / x) / 2.0
        
        if abs(x_new - x) < tolerance:
            return x_new, iterations
        
        x = x_new
    
    return x, iterations


def binary_search(n: float, tolerance: float = 1e-10, max_iterations: int = 1000) -> Tuple[float, int]:
    """
    Approximate square root using binary search.
    
    Args:
        n: Number to find square root of
        tolerance: Convergence tolerance
        max_iterations: Maximum number of iterations
        
    Returns:
        Tuple of (approximation, number of iterations)
    """
    if n < 0:
        raise ValueError("Cannot compute square root of negative number")
    if n == 0:
        return 0.0, 0
    if n == 1:
        return 1.0, 0
    
    # Initial bounds
    low = 0.0
    high = n if n > 1 else 1.0
    iterations = 0
    
    for _ in range(max_iterations):
        iterations += 1
        mid = (low + high) / 2.0
        square = mid * mid
        
        # A small squared residual can hide a large root error near zero.
        if square == n:
            return mid, iterations
        
        if square < n:
            low = mid
        else:
            high = mid
        
        if high - low < tolerance:
            return mid, iterations
    
    return (low + high) / 2.0, iterations


def continued_fractions(n: float, depth: int = 100) -> Tuple[float, int]:
    """
    Approximate square root using continued fractions.
    
    For √n, the continued fraction is periodic: [a0; a1, a2, ...]
    We evaluate from the bottom up for numerical stability.
    
    Args:
        n: Number to find square root of
        depth: Depth of continued fraction expansion
        
    Returns:
        Tuple of (approximation, depth used)
    """
    if n < 0:
        raise ValueError("Cannot compute square root of negative number")
    if n == 0:
        return 0.0, 0
    
    # For √n, we need integer part
    a0 = int(math.sqrt(n))
    if a0 * a0 == n:
        return float(a0), 1
    
    # For periodic continued fractions of square roots
    # √n = a0 + 1/(a1 + 1/(a2 + ...))
    # For √2 and √5, we use known periodic patterns
    
    if n == 2:
        # √2 = [1; 2, 2, 2, ...]
        # Evaluate from the bottom: start with 2, then build up
        result = 2.0
        for _ in range(depth - 1):
            result = 2 + 1 / result
        result = a0 + 1 / result
        return result, depth
    
    elif n == 5:
        # √5 = [2; 4, 4, 4, ...]
        result = 4.0
        for _ in range(depth - 1):
            result = 4 + 1 / result
        result = a0 + 1 / result
        return result, depth
    
    else:
        # General case: use Newton's method approximation for simplicity
        return newton_raphson(n)[0], depth


def taylor_expansion(n: float, terms: int = 50) -> Tuple[float, int]:
    """
    Approximate square root using Taylor expansion around x=1.
    
    √(1+x) = 1 + x/2 - x²/8 + x³/16 - 5x⁴/128 + ...
    
    For √n, we write n = 1 + x, so x = n - 1
    If n is far from 1, we normalize to keep |x| < 1
    
    Args:
        n: Number to find square root of
        terms: Number of terms in expansion
        
    Returns:
        Tuple of (approximation, number of terms used)
    """
    if n < 0:
        raise ValueError("Cannot compute square root of negative number")
    if n == 0:
        return 0.0, 0
    if n == 1:
        return 1.0, 0
    
    # If n is far from 1, normalize it
    # Find m such that n = m² * (1 + x) where |x| < 1 for convergence
    # Strategy: normalize to [0.25, 1) or [1, 1.5) to ensure |x| < 0.5
    n_normalized = n
    m = 1.0
    
    # Normalize to [1, 1.5) by dividing by 4 when >= 1.5
    # This ensures x = n_normalized - 1 is in [0, 0.5) for good convergence
    while n_normalized >= 1.5:
        n_normalized /= 4
        m *= 2
    
    # If n_normalized < 1, we can expand √(1+x) with negative x
    # This works since the series converges for |x| < 1
    # But for better convergence, let's normalize up
    while n_normalized < 1:
        n_normalized *= 4
        m /= 2
    
    # If we ended up >= 1.5 after normalization up, divide once
    if n_normalized >= 1.5:
        n_normalized /= 4
        m *= 2
    
    x = n_normalized - 1
    
    # Taylor series using binomial expansion: √(1+x) = Σ C(1/2, k) * x^k
    # C(1/2, 0) = 1
    # C(1/2, k) = (1/2)(1/2-1)...(1/2-k+1) / k!
    result = 1.0
    term = 1.0
    
    for k in range(1, terms + 1):
        # Calculate binomial coefficient C(1/2, k)
        # C(1/2, k) = C(1/2, k-1) * (1/2 - k + 1) / k
        term *= (0.5 - k + 1) / k
        term *= x
        result += term
        
        if abs(term) < 1e-15:
            return result * m, k
    
    return result * m, terms


def monte_carlo_geometric(n: float, samples: int = 1000000) -> Tuple[float, int]:
    """
    Approximate square root using Monte Carlo geometric method.
    
    Geometric interpretation: For a random x uniformly distributed in [0, M],
    where M is an upper bound for √n, the probability that x <= √n is √n/M.
    Since x <= √n iff x² <= n, we can estimate:
    √n ≈ M * (count of samples where x² <= n) / total_samples
    
    Args:
        n: Number to find square root of
        samples: Number of Monte Carlo samples
        
    Returns:
        Tuple of (approximation, number of samples used)
    """
    if n < 0:
        raise ValueError("Cannot compute square root of negative number")
    if n == 0:
        return 0.0, 0
    if n == 1:
        return 1.0, 0
    
    # Upper bound for √n: choose M such that M >= √n
    # For n > 1, M = n works (since √n <= n)
    # For n < 1, M = 1 works (since √n <= 1 when n <= 1)
    M = n if n > 1 else 1.0
    
    # Sample points and count how many satisfy x² <= n
    # This is equivalent to counting x <= √n
    count = 0
    for _ in range(samples):
        x = random.uniform(0, M)
        if x * x <= n:
            count += 1
    
    # Probability P(x <= √n) = √n / M
    # So √n = M * P(x <= √n) ≈ M * (count / samples)
    estimation = M * (count / samples)
    
    return estimation, samples


def compare_methods(target: float, methods: dict, true_value: float = None) -> dict:
    """
    Compare all methods for runtime and accuracy.
    
    Args:
        target: Number to find square root of (e.g., 2 or 5)
        methods: Dictionary mapping method names to functions
        true_value: True value for comparison (if None, uses math.sqrt)
        
    Returns:
        Dictionary with results for each method
    """
    if true_value is None:
        true_value = math.sqrt(target)
    
    results = {}
    
    for method_name, method_func in methods.items():
        # Measure runtime
        start_time = time.perf_counter()
        approximation, iterations = method_func(target)
        end_time = time.perf_counter()
        
        runtime = end_time - start_time
        error = abs(approximation - true_value)
        relative_error = error / true_value if true_value != 0 else error
        
        results[method_name] = {
            'approximation': approximation,
            'true_value': true_value,
            'error': error,
            'relative_error': relative_error,
            'runtime': runtime,
            'iterations': iterations
        }
    
    return results


if __name__ == "__main__":
    # Test all methods
    test_values = [2, 5]
    
    # Define methods with appropriate parameters
    methods = {
        'Newton–Raphson': lambda n: newton_raphson(n, tolerance=1e-10),
        'Binary Search': lambda n: binary_search(n, tolerance=1e-10),
        'Continued Fractions': lambda n: continued_fractions(n, depth=100),
        'Taylor Expansion': lambda n: taylor_expansion(n, terms=50),
        'Monte Carlo': lambda n: monte_carlo_geometric(n, samples=1000000)
    }
    
    print("Square Root Approximation Comparison\n")
    print("=" * 80)
    
    for target in test_values:
        true_value = math.sqrt(target)
        print(f"\nApproximating √{target} (True value: {true_value:.15f})\n")
        print("-" * 80)
        
        results = compare_methods(target, methods, true_value)
        
        # Sort by runtime
        sorted_results = sorted(results.items(), key=lambda x: x[1]['runtime'])
        
        print(f"{'Method':<25} {'Approximation':<20} {'Error':<15} {'Runtime (s)':<15} {'Iterations':<12}")
        print("-" * 80)
        
        for method_name, result in sorted_results:
            print(f"{method_name:<25} {result['approximation']:<20.15f} "
                  f"{result['error']:<15.2e} {result['runtime']:<15.6f} "
                  f"{result['iterations']:<12}")


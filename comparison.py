"""
Comprehensive comparison of square root approximation methods.

Compares runtime vs accuracy for different methods and visualizes results.
"""

import math
import time
from square_root_methods import (
    newton_raphson,
    binary_search,
    continued_fractions,
    taylor_expansion,
    monte_carlo_geometric
)


def run_comparison(target: float, iterations: int = 5) -> dict:
    """
    Run comparison with multiple iterations to get average runtime.
    
    Args:
        target: Number to find square root of
        iterations: Number of iterations for averaging runtime
        
    Returns:
        Dictionary with results for each method
    """
    true_value = math.sqrt(target)
    
    methods = {
        'Newton–Raphson': lambda n: newton_raphson(n, tolerance=1e-10),
        'Binary Search': lambda n: binary_search(n, tolerance=1e-10),
        'Continued Fractions': lambda n: continued_fractions(n, depth=100),
        'Taylor Expansion': lambda n: taylor_expansion(n, terms=50),
        'Monte Carlo': lambda n: monte_carlo_geometric(n, samples=1000000)
    }
    
    results = {}
    
    for method_name, method_func in methods.items():
        runtimes = []
        approximations = []
        iteration_counts = []
        
        # Run multiple times for better timing statistics
        for _ in range(iterations):
            start_time = time.perf_counter()
            approximation, iteration_count = method_func(target)
            end_time = time.perf_counter()
            
            runtimes.append(end_time - start_time)
            approximations.append(approximation)
            iteration_counts.append(iteration_count)
        
        # Average results
        avg_runtime = sum(runtimes) / len(runtimes)
        avg_approximation = sum(approximations) / len(approximations)
        avg_iterations = sum(iteration_counts) / len(iteration_counts)
        
        error = abs(avg_approximation - true_value)
        relative_error = error / true_value if true_value != 0 else error
        
        results[method_name] = {
            'approximation': avg_approximation,
            'true_value': true_value,
            'error': error,
            'relative_error': relative_error,
            'runtime': avg_runtime,
            'iterations': int(avg_iterations),
            'min_runtime': min(runtimes),
            'max_runtime': max(runtimes)
        }
    
    return results


def print_detailed_comparison(target: float):
    """Print detailed comparison results for a given target."""
    print("\n" + "=" * 100)
    print(f"Detailed Comparison for √{target}")
    print("=" * 100)
    
    results = run_comparison(target, iterations=5)
    
    # Sort by runtime (fastest first)
    sorted_results = sorted(results.items(), key=lambda x: x[1]['runtime'])
    
    print(f"\n{'Method':<25} {'Approximation':<20} {'Absolute Error':<18} {'Relative Error':<18} {'Avg Runtime (s)':<18} {'Iterations':<12}")
    print("-" * 100)
    
    for method_name, result in sorted_results:
        print(f"{method_name:<25} {result['approximation']:<20.15f} "
              f"{result['error']:<18.2e} {result['relative_error']:<18.2e} "
              f"{result['runtime']:<18.6f} {result['iterations']:<12}")
    
    # Runtime vs Accuracy analysis
    print("\n" + "=" * 100)
    print("Runtime vs Accuracy Analysis")
    print("=" * 100)
    
    # Sort by accuracy (best first)
    accuracy_sorted = sorted(results.items(), key=lambda x: x[1]['error'])
    
    print(f"\n{'Method':<25} {'Error':<18} {'Runtime (s)':<18} {'Efficiency Score':<18}")
    print("-" * 100)
    print("(Efficiency = 1 / (error * runtime))")
    
    for method_name, result in accuracy_sorted:
        efficiency = 1.0 / (result['error'] * result['runtime']) if result['error'] > 0 else float('inf')
        print(f"{method_name:<25} {result['error']:<18.2e} {result['runtime']:<18.6f} {efficiency:<18.2e}")


def print_summary_table():
    """Print a summary table comparing all methods for both √2 and √5."""
    print("\n" + "=" * 120)
    print("SUMMARY: Comparison of Square Root Approximation Methods")
    print("=" * 120)
    
    targets = [2, 5]
    
    for target in targets:
        print(f"\n{'=' * 120}")
        print(f"√{target} (True value: {math.sqrt(target):.15f})")
        print("=" * 120)
        
        results = run_comparison(target, iterations=3)
        
        # Sort by efficiency (error * runtime, lower is better)
        sorted_results = sorted(results.items(), 
                              key=lambda x: x[1]['error'] * x[1]['runtime'])
        
        print(f"\n{'Rank':<6} {'Method':<25} {'Error':<18} {'Runtime (s)':<18} {'Iterations':<12} {'Approximation':<20}")
        print("-" * 120)
        
        for rank, (method_name, result) in enumerate(sorted_results, 1):
            print(f"{rank:<6} {method_name:<25} {result['error']:<18.2e} "
                  f"{result['runtime']:<18.6f} {result['iterations']:<12} "
                  f"{result['approximation']:<20.15f}")


if __name__ == "__main__":
    print("\n" + "=" * 120)
    print("SQUARE ROOT APPROXIMATION METHODS COMPARISON")
    print("=" * 120)
    
    # Detailed comparisons
    for target in [2, 5]:
        print_detailed_comparison(target)
    
    # Summary table
    print_summary_table()
    
    print("\n" + "=" * 120)
    print("KEY OBSERVATIONS:")
    print("=" * 120)
    print("""
1. Newton–Raphson: Fastest convergence, excellent accuracy, very few iterations needed
2. Binary Search: Steady and reliable, good accuracy, moderate iterations
3. Continued Fractions: Excellent accuracy for specific numbers (√2, √5), fixed depth
4. Taylor Expansion: Good for numbers close to 1, accuracy depends on normalization
5. Monte Carlo: Slowest method, lower accuracy, requires many samples
    """)


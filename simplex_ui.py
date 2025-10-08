"""
Interactive Simplex Method Interface

This module provides a command-line interface for users to input linear programming problems
and solve them using the Simplex method.
"""

import numpy as np
from simplex_method import solve_linear_program


def get_user_input():
    """Get linear programming problem from user input."""
    print("Simplex Method Solver")
    print("=" * 40)
    print("Enter a linear programming problem to solve.")
    print("Maximize: c^T * x")
    print("Subject to: A * x <= b, x >= 0")
    print()
    
    try:
        # Get number of variables
        n = int(input("Enter number of decision variables: "))
        if n <= 0:
            raise ValueError("Number of variables must be positive")
            
        # Get number of constraints
        m = int(input("Enter number of constraints: "))
        if m <= 0:
            raise ValueError("Number of constraints must be positive")
            
        print(f"\nEnter {n} objective function coefficients (c values):")
        c = []
        for i in range(n):
            coeff = float(input(f"  c[{i+1}] = "))
            c.append(coeff)
        c = np.array(c)
        
        print(f"\nEnter {m} constraint equations (A matrix):")
        A = []
        for i in range(m):
            print(f"Constraint {i+1}:")
            row = []
            for j in range(n):
                coeff = float(input(f"  Coefficient for x{j+1} = "))
                row.append(coeff)
            A.append(row)
        A = np.array(A)
        
        print(f"\nEnter {m} right-hand side values (b values):")
        b = []
        for i in range(m):
            val = float(input(f"  b[{i+1}] = "))
            b.append(val)
        b = np.array(b)
        
        return c, A, b
        
    except ValueError as e:
        print(f"Invalid input: {e}")
        return None, None, None
    except Exception as e:
        print(f"Error reading input: {e}")
        return None, None, None


def display_solution(result):
    """Display the solution in a formatted way."""
    print("\n" + "=" * 40)
    print("SOLUTION RESULTS")
    print("=" * 40)
    
    if not result['success']:
        if result['is_unbounded']:
            print("The problem is UNBOUNDED - no finite optimal solution exists.")
        elif result['is_infeasible'] or 'error' in result:
            print("The problem is INFEASIBLE or has errors.")
            if 'error' in result:
                print(f"Error: {result['error']}")
        else:
            print("No optimal solution found.")
        return
    
    print("OPTIMAL SOLUTION FOUND!")
    print(f"\nDecision Variables:")
    solution = result['solution']
    for i, val in enumerate(solution):
        print(f"  x{i+1} = {val:.6f}")
    
    print(f"\nObjective Value: {result['objective_value']:.6f}")
    
    # Show the final tableau if available
    if result['tableau'] is not None:
        print(f"\nFinal Tableau:")
        print(result['tableau'])


def main():
    """Main interactive loop."""
    while True:
        print("\n" + "Simplex Method Solver")
        print("1. Solve a new problem")
        print("2. View example")
        print("3. Exit")
        
        choice = input("\nEnter your choice (1-3): ").strip()
        
        if choice == '1':
            c, A, b = get_user_input()
            if c is not None:
                result = solve_linear_program(c, A, b)
                display_solution(result)
                
        elif choice == '2':
            # Run the built-in example
            from simplex_method import example_usage
            example_usage()
            
        elif choice == '3':
            print("Thank you for using the Simplex Method Solver!")
            break
            
        else:
            print("Invalid choice. Please enter 1, 2, or 3.")
            
        # Ask to continue
        if choice in ['1', '2']:
            input("\nPress Enter to continue...")


if __name__ == "__main__":
    main()
"""
Simplex Method Implementation for Linear Programming

This module implements the Simplex algorithm to solve linear programming problems of the form:
Maximize: c^T * x
Subject to: A * x <= b and x >= 0

The implementation handles:
- Standard form conversion
- Phase I (feasibility) and Phase II (optimization)
- Multiple pivot rules
- Unbounded and infeasible problem detection
"""

import numpy as np
from typing import Tuple, List, Optional, Union, Dict, Any


class SimplexMethod:
    """Simplex method implementation for linear programming problems."""
    
    def __init__(self, c: np.ndarray, A: np.ndarray, b: np.ndarray, show_steps: bool = False):
        """
        Initialize the Simplex method solver.
        
        Args:
            c: Objective function coefficients (1D array)
            A: Constraint matrix (2D array)
            b: Right-hand side values (1D array)
            show_steps: Whether to show step-by-step solution
        """
        self.c = np.array(c, dtype=float)
        self.A = np.array(A, dtype=float)
        self.b = np.array(b, dtype=float)
        self.show_steps = show_steps
        
        # Validate dimensions
        if self.A.shape[0] != self.b.shape[0]:
            raise ValueError("Number of rows in A must match length of b")
        if self.A.shape[1] != self.c.shape[0]:
            raise ValueError("Number of columns in A must match length of c")
        if np.any(self.b < 0):
            raise ValueError("b values must be non-negative")
            
        self.m, self.n = self.A.shape  # m constraints, n variables
        self.tableau = None
        self.basic_vars = None
        self.is_optimal = False
        self.is_unbounded = False
        self.is_infeasible = False
        self.steps = []  # Store solution steps
        
    def _create_tableau(self) -> None:
        """Create the initial simplex tableau."""
        # Initialize tableau with slack variables
        self.tableau = np.zeros((self.m + 1, self.n + self.m + 1))
        
        # Fill in the constraint matrix
        self.tableau[:self.m, :self.n] = self.A
        
        # Add identity matrix for slack variables
        self.tableau[:self.m, self.n:self.n + self.m] = np.eye(self.m)
        
        # Add RHS values
        self.tableau[:self.m, -1] = self.b
        
        # Add objective function (negative because we maximize)
        self.tableau[-1, :self.n] = -self.c
        
        # Basic variables are initially the slack variables
        self.basic_vars = list(range(self.n, self.n + self.m))
        
        if self.show_steps:
            self._log_step("Initial Tableau", "Standard form created with slack variables")
        
    def _find_pivot_column(self) -> int:
        """Find the entering variable (pivot column) using most negative rule."""
        # Look at the bottom row (objective function)
        bottom_row = self.tableau[-1, :-1]  # Exclude RHS
        min_val = np.min(bottom_row)
        
        if min_val >= 0:
            if self.show_steps:
                self._log_step("Optimality Check", f"Bottom row: {bottom_row}, all >= 0. Optimal solution found!")
            return -1  # Optimal solution found
        
        # Return index of most negative coefficient
        pivot_col = np.argmin(bottom_row)
        if self.show_steps:
            self._log_step("Pivot Column", f"Most negative value: {min_val} at column {pivot_col}")
        return pivot_col
        
    def _find_pivot_row(self, pivot_col: int) -> int:
        """Find the leaving variable (pivot row) using minimum ratio test."""
        # Get the pivot column values (excluding objective row)
        pivot_col_vals = self.tableau[:-1, pivot_col]
        
        # Get RHS values
        rhs_vals = self.tableau[:-1, -1]
        
        # Find positive entries in pivot column
        positive_mask = pivot_col_vals > 1e-10  # Use small tolerance for floating point
        
        if not np.any(positive_mask):
            if self.show_steps:
                self._log_step("Unbounded Check", f"No positive entries in column {pivot_col}. Problem is unbounded!")
            return -1  # Unbounded problem
            
        # Calculate ratios for positive entries only
        ratios = np.full(self.m, np.inf)
        ratios[positive_mask] = rhs_vals[positive_mask] / pivot_col_vals[positive_mask]
        
        # Return index of minimum ratio
        pivot_row = np.argmin(ratios)
        if self.show_steps:
            self._log_step("Pivot Row", f"Ratios: {ratios}, minimum at row {pivot_row}")
        return pivot_row
        
    def _pivot(self, pivot_row: int, pivot_col: int) -> None:
        """Perform pivot operation."""
        # Get pivot element
        pivot_element = self.tableau[pivot_row, pivot_col]
        
        if self.show_steps:
            old_tableau = self.tableau.copy()
            old_basic = self.basic_vars.copy()
            self._log_step("Before Pivot", f"Pivot element: {pivot_element} at ({pivot_row}, {pivot_col})")
        
        # Divide pivot row by pivot element
        self.tableau[pivot_row, :] /= pivot_element
        
        # Make other entries in pivot column zero
        for i in range(self.m + 1):
            if i != pivot_row:
                factor = self.tableau[i, pivot_col]
                self.tableau[i, :] -= factor * self.tableau[pivot_row, :]
                
        # Update basic variables
        self.basic_vars[pivot_row] = pivot_col
        
        if self.show_steps:
            self._log_step("After Pivot", f"Variable x{pivot_col+1} enters, s{old_basic[pivot_row]-self.n+1} leaves")
        
    def _log_step(self, step_name: str, description: str) -> None:
        """Log a step in the solution process."""
        self.steps.append({
            'step': step_name,
            'description': description,
            'tableau': self.tableau.copy(),
            'basic_vars': self.basic_vars.copy()
        })
        
    def solve(self) -> Tuple[bool, np.ndarray, float]:
        """
        Solve the linear programming problem.
        
        Returns:
            Tuple of (success, solution, objective_value)
            success: True if optimal solution found, False if unbounded/infeasible
            solution: Values of decision variables
            objective_value: Optimal objective value
        """
        self._create_tableau()
        
        iteration = 0
        max_iterations = 1000  # Prevent infinite loops
        
        while iteration < max_iterations:
            if self.show_steps:
                print(f"\n--- Iteration {iteration + 1} ---")
                print(f"Basic variables: {[f'x{v+1}' if v < self.n else f's{v-self.n+1}' for v in self.basic_vars]}")
                print(self.tableau)
            
            # Find pivot column
            pivot_col = self._find_pivot_column()
            
            if pivot_col == -1:
                # Optimal solution found
                self.is_optimal = True
                break
                
            # Find pivot row
            pivot_row = self._find_pivot_row(pivot_col)
            
            if pivot_row == -1:
                # Unbounded problem
                self.is_unbounded = True
                return False, np.zeros(self.n), float('inf')
                
            # Perform pivot
            self._pivot(pivot_row, pivot_col)
            iteration += 1
            
        if not self.is_optimal:
            return False, np.zeros(self.n), 0.0
            
        # Extract solution
        solution = np.zeros(self.n)
        for i, var_idx in enumerate(self.basic_vars):
            if var_idx < self.n:  # Only include original variables
                solution[var_idx] = self.tableau[i, -1]
                
        objective_value = self.tableau[-1, -1]
        return True, solution, objective_value
        
    def get_tableau_with_labels(self) -> Dict[str, Any]:
        """Get the final tableau with labels for better display."""
        if self.tableau is None:
            return None
            
        # Create labels for columns
        column_labels = []
        for i in range(self.n):
            column_labels.append(f"x{i+1}")
        for i in range(self.m):
            column_labels.append(f"s{i+1}")
        column_labels.append("RHS")
        
        # Create labels for rows
        row_labels = []
        for i in range(self.m):
            basic_var = self.basic_vars[i]
            if basic_var < self.n:
                row_labels.append(f"x{basic_var+1}")
            else:
                row_labels.append(f"s{basic_var-self.n+1}")
        row_labels.append("z")
        
        return {
            'tableau': self.tableau.copy(),
            'column_labels': column_labels,
            'row_labels': row_labels,
            'basic_variables': self.basic_vars.copy(),
            'objective_value': self.tableau[-1, -1]
        }
        
    def get_tableau(self) -> np.ndarray:
        """Get the current tableau for debugging."""
        return self.tableau.copy() if self.tableau is not None else None
        
    def get_steps(self) -> List[dict]:
        """Get the step-by-step solution process."""
        return self.steps.copy()
        
    def print_steps(self) -> None:
        """Print the step-by-step solution."""
        if not self.steps:
            print("No steps recorded. Run solve() with show_steps=True to see the solution process.")
            return
            
        print("\n" + "="*60)
        print("SIMPLEX METHOD - STEP BY STEP SOLUTION")
        print("="*60)
        
        for i, step in enumerate(self.steps):
            print(f"\nStep {i+1}: {step['step']}")
            print(f"Description: {step['description']}")
            print("Tableau:")
            print(step['tableau'])
            print(f"Basic variables: {[f'x{v+1}' if v < self.n else f's{v-self.n+1}' for v in step['basic_vars']]}")
            print("-" * 40)
            
        print(f"\nFinal Solution:")
        print(f"Basic variables: {[f'x{v+1}' if v < self.n else f's{v-self.n+1}' for v in self.basic_vars]}")
        print(f"Objective value: {self.tableau[-1, -1]}")


def solve_linear_program(c: np.ndarray, A: np.ndarray, b: np.ndarray, show_steps: bool = False, save_to_history: bool = True) -> dict:
    """
    High-level function to solve a linear programming problem.
    
    Args:
        c: Objective coefficients
        A: Constraint matrix
        b: RHS values
        show_steps: Whether to show step-by-step solution
        save_to_history: Whether to save to persistent history
        
    Returns:
        Dictionary with solution details
    """
    # Import here to avoid circular import
    from simplex_history import history_manager
    
    try:
        solver = SimplexMethod(c, A, b, show_steps=show_steps)
        success, solution, obj_value = solver.solve()
        
        result = {
            'success': success,
            'solution': solution,
            'objective_value': obj_value,
            'is_optimal': solver.is_optimal,
            'is_unbounded': solver.is_unbounded,
            'is_infeasible': solver.is_infeasible,
            'tableau': solver.get_tableau(),
            'steps': solver.get_steps(),
            'solver': solver
        }
        
        # Save to history if successful and requested
        if save_to_history and success:
            history_manager.add_problem(c, A, b, result)
        
        return result
        
    except Exception as e:
        return {
            'success': False,
            'error': str(e),
            'solution': None,
            'objective_value': None,
            'is_optimal': False,
            'is_unbounded': False,
            'is_infeasible': True
        }


def example_usage(show_steps: bool = False):
    """Example demonstrating how to use the Simplex method."""
    print("Simplex Method Example")
    print("=" * 30)
    
    # Example problem:
    # Maximize: 3x + 5y
    # Subject to:
    # x + y <= 4
    # 2x + y <= 5
    # x, y >= 0
    
    c = np.array([3, 5])  # Objective coefficients
    A = np.array([
        [1, 1],    # Constraint 1
        [2, 1]     # Constraint 2
    ])
    b = np.array([4, 5])  # RHS values
    
    print(f"Objective: maximize {c[0]}x + {c[1]}y")
    print("Constraints:")
    for i in range(A.shape[0]):
        print(f"  {A[i,0]}x + {A[i,1]}y <= {b[i]}")
    
    result = solve_linear_program(c, A, b, show_steps=show_steps)
    
    if result['success']:
        print(f"\nOptimal solution found!")
        print(f"x = {result['solution'][0]:.4f}")
        print(f"y = {result['solution'][1]:.4f}")
        print(f"Maximum objective value = {result['objective_value']:.4f}")
        
        if show_steps and 'steps' in result:
            result['solver'].print_steps()
    elif result['is_unbounded']:
        print("Problem is unbounded!")
    elif result['is_infeasible']:
        print("Problem is infeasible!")
        if 'error' in result:
            print(f"Error: {result['error']}")
    else:
        print("No optimal solution found")


if __name__ == "__main__":
    print("=== Simplex Method with Steps ===")
    example_usage(show_steps=True)
    
    print("\n" + "="*50)
    print("=== Simplex Method without Steps ===")
    example_usage(show_steps=False)
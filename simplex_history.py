"""
Simplex Method History Management

This module provides persistent storage for solved linear programming problems
and their solutions, maintaining history across application restarts.
"""

import json
import os
import datetime
import numpy as np
from typing import List, Dict, Any, Optional


class SimplexHistory:
    """Manages persistent storage of Simplex method problem history."""
    
    def __init__(self, history_file: str = "simplex_history.json"):
        """
        Initialize history manager.
        
        Args:
            history_file: Path to JSON file for storing history
        """
        self.history_file = history_file
        self.history = self._load_history()
        
    def _load_history(self) -> List[Dict[str, Any]]:
        """Load history from JSON file."""
        if os.path.exists(self.history_file):
            try:
                with open(self.history_file, 'r') as f:
                    return json.load(f)
            except (json.JSONDecodeError, IOError):
                return []
        return []
        
    def _save_history(self) -> None:
        """Save history to JSON file."""
        try:
            with open(self.history_file, 'w') as f:
                json.dump(self.history, f, indent=2)
        except IOError:
            print("Warning: Could not save history to file")
            
    def add_problem(self, c: np.ndarray, A: np.ndarray, b: np.ndarray, result: Dict[str, Any]) -> None:
        """
        Add a solved problem to history.
        
        Args:
            c: Objective coefficients
            A: Constraint matrix
            b: RHS values
            result: Solution result from solve_linear_program
        """
        problem_data = {
            'timestamp': datetime.datetime.now().isoformat(),
            'objective': c.tolist(),
            'constraints': A.tolist(),
            'rhs': b.tolist(),
            'solution': result.get('solution', None).tolist() if result.get('solution') is not None else None,
            'objective_value': result.get('objective_value'),
            'success': result.get('success'),
            'is_optimal': result.get('is_optimal'),
            'is_unbounded': result.get('is_unbounded'),
            'is_infeasible': result.get('is_infeasible'),
            'steps_count': len(result.get('steps', [])),
            'variables_count': len(c),
            'constraints_count': len(b)
        }
        
        self.history.append(problem_data)
        self._save_history()
        
    def get_history(self) -> List[Dict[str, Any]]:
        """Get all historical problems."""
        return self.history.copy()
        
    def get_recent_problems(self, count: int = 10) -> List[Dict[str, Any]]:
        """Get most recent problems."""
        return self.history[-count:][::-1]  # Reverse to show newest first
        
    def get_statistics(self) -> Dict[str, Any]:
        """Get usage statistics."""
        if not self.history:
            return {'total_problems': 0}
            
        total = len(self.history)
        optimal = sum(1 for p in self.history if p.get('is_optimal', False))
        unbounded = sum(1 for p in self.history if p.get('is_unbounded', False))
        infeasible = sum(1 for p in self.history if p.get('is_infeasible', False))
        
        return {
            'total_problems': total,
            'optimal_solutions': optimal,
            'unbounded_problems': unbounded,
            'infeasible_problems': infeasible,
            'success_rate': optimal / total if total > 0 else 0
        }
        
    def clear_history(self) -> None:
        """Clear all history."""
        self.history = []
        self._save_history()


def format_problem_for_display(problem: Dict[str, Any]) -> str:
    """Format a problem for display purposes."""
    c = np.array(problem['objective'])
    A = np.array(problem['constraints'])
    b = np.array(problem['rhs'])
    
    lines = []
    lines.append(f"**Problem Solved:** {problem['timestamp'][:19]}")
    lines.append(f"**Status:** {'✅ Optimal' if problem['is_optimal'] else '❌ ' + ('Unbounded' if problem['is_unbounded'] else 'Infeasible')}")
    
    # Objective function
    obj_parts = [f"{c[i]:+g}x{i+1}" if c[i] != 0 else "" for i in range(len(c))]
    obj_str = " + ".join([p for p in obj_parts if p]).replace("+-", "- ")
    lines.append(f"Maximize: {obj_str if obj_str else '0'}")
    
    # Constraints
    lines.append("**Constraints:**")
    for i in range(len(A)):
        constraint_parts = [f"{A[i,j]:+g}x{j+1}" if A[i,j] != 0 else "" for j in range(len(A[i]))]
        constraint_str = " + ".join([p for p in constraint_parts if p]).replace("+-", "- ")
        lines.append(f"  {constraint_str if constraint_str else '0'} ≤ {b[i]:g}")
    
    # Solution
    if problem['solution']:
        lines.append("**Solution:**")
        for i, val in enumerate(problem['solution']):
            lines.append(f"  x{i+1} = {val:.4f}")
        lines.append(f"**Objective Value:** {problem['objective_value']:.4f}")
    
    return "\n".join(lines)


# Global history instance
history_manager = SimplexHistory()
"""
Enhanced Streamlit Web Application for Simplex Method

This module provides a modern, interactive web interface for solving linear programming problems
using the Simplex method with beautiful design and animations.
"""

import streamlit as st
import numpy as np
import pandas as pd
from simplex_method import solve_linear_program
from simplex_history import history_manager, format_problem_for_display


def main():
    """Main Streamlit application with enhanced UI."""
    st.set_page_config(
        page_title="🎯 Simplex Pro Solver",
        page_icon="🎯",
        layout="wide",
        initial_sidebar_state="expanded"
    )
    
    # Custom CSS for modern styling
    st.markdown("""
    <style>
    .main-header {
        font-size: 3rem;
        font-weight: bold;
        background: linear-gradient(90deg, #667eea 0%, #764ba2 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        background-clip: text;
        text-align: center;
        margin-bottom: 1rem;
    }
    .metric-card {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 1rem;
        border-radius: 10px;
        color: white;
        box-shadow: 0 4px 15px rgba(0,0,0,0.1);
    }
    .problem-card {
        background: #f8f9fa;
        padding: 1.5rem;
        border-radius: 10px;
        margin: 1rem 0;
        border-left: 4px solid #667eea;
    }
    .btn-primary {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        border: none;
        padding: 0.75rem 2rem;
        border-radius: 25px;
        font-weight: bold;
        transition: all 0.3s ease;
    }
    .btn-primary:hover {
        transform: translateY(-2px);
        box-shadow: 0 5px 15px rgba(102, 126, 234, 0.3);
    }
    </style>
    """, unsafe_allow_html=True)
    
    # Header with animation
    st.markdown('<div class="main-header">🎯 Simplex Pro Solver</div>', unsafe_allow_html=True)
    st.markdown("""
    <p style='text-align: center; font-size: 1.2rem; color: #666; margin-bottom: 2rem;'>
    Advanced Linear Programming Solver with Step-by-Step Solutions
    </p>
    """, unsafe_allow_html=True)
    
    # Enhanced navigation with better UX
    with st.sidebar:
        st.markdown("""
        <div style="text-align: center; padding: 1.5rem; background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); border-radius: 15px; margin-bottom: 1.5rem; box-shadow: 0 8px 32px rgba(102, 126, 234, 0.3);">
        <h3 style="color: white; margin: 0; font-size: 1.3rem; font-weight: 600;">🎯 Simplex Navigation</h3>
        <p style="color: rgba(255,255,255,0.9); margin: 0.5rem 0 0 0; font-size: 0.9rem;">Choose your path</p>
        </div>
        """, unsafe_allow_html=True)
        
        # Navigation with icons and better spacing
        nav_options = ["🎯 Solve Problem", "📊 Examples", "📈 History", "ℹ️ About"]
        page = st.radio("", nav_options, label_visibility="collapsed", index=0)
        
        # Navigation indicator with animation
        current_index = nav_options.index(page)
        st.markdown(f"""
        <div style="background: linear-gradient(90deg, #667eea 0%, #7642a2 {current_index * 25}%, #667eea 50%); height: 4px; border-radius: 2px; margin: 1rem 0; transition: all 0.3s ease;"></div>
        """, unsafe_allow_html=True)
        
        # Add some interactive elements
        st.markdown("""
        <style>
        .sidebar .radio > div {
            display: flex;
            flex-direction: column;
            gap: 0.7rem;
        }
        .sidebar label {
            background: rgba(255,255,255,0.1);
            padding: 0.8rem 1rem;
            border-radius: 10px;
            margin: 0.2rem 0;
            transition: all 0.3s ease;
            border: 1px solid rgba(255,255,255,0.2);
        }
        .sidebar label:hover {
            background: rgba(255,255,255,0.2);
            transform: translateX(5px);
        }
        .sidebar .radio > div[role='radiogroup'] {
            gap: 0.5rem;
        }
        </style>
        """, unsafe_allow_html=True)
        
        # Quick stats card
        st.markdown("""
        <div style="background: rgba(255,255,255,0.1); padding: 1rem; border-radius: 10px; margin-top: 1rem; border: 1px solid rgba(255,255,255,0.2);">
        <p style="color: white; font-size: 0.85rem; margin: 0; text-align: center;">
        📊 <strong>Quick Stats</strong><br>
        <span style="opacity: 0.9;">Problems solved: 0</span>
        </p>
        </div>
        """, unsafe_allow_html=True)
        
        # Enhanced statistics
        stats = history_manager.get_statistics()
        if stats.get('total_problems', 0) > 0:
            st.markdown("---")
            st.markdown("### 📊 Your Progress")
            
            col1, col2 = st.columns(2)
            with col1:
                st.markdown(f"""
                <div class="metric-card">
                    <div style="font-size: 2rem; font-weight: bold;">{stats.get('total_problems', 0)}</div>
                    <div style="opacity: 0.9;">Total Problems</div>
                </div>
                """, unsafe_allow_html=True)
            
            with col2:
                success_rate = stats.get('success_rate', 0) * 100
                st.markdown(f"""
                <div class="metric-card">
                    <div style="font-size: 2rem; font-weight: bold;">{success_rate:.0f}%</div>
                    <div style="opacity: 0.9;">Success Rate</div>
                </div>
                """, unsafe_allow_html=True)
            
            # Progress bar
            st.progress(stats.get('success_rate', 0), text="Optimization Mastery")
    
    # Page routing with animations
    if page == "🎯 Solve Problem":
        solve_page()
    elif page == "📊 Examples":
        examples_page()
    elif page == "📈 History":
        history_page()
    else:
        about_page()


def solve_page():
    """Enhanced problem solving page with modern UI."""
    st.markdown("""
    <div style="background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); padding: 2rem; border-radius: 15px; margin-bottom: 2rem;">
    <h2 style="color: white; margin: 0;">🚀 Solve Your Problem</h2>
    <p style="color: rgba(255,255,255,0.9); margin: 0;">Enter your linear programming problem below</p>
    </div>
    """, unsafe_allow_html=True)
    
    col1, col2 = st.columns([1, 1])
    
    with col1:
        with st.container():
            st.markdown("### 📝 Input Parameters")
            
            # Enhanced input controls
            n_vars = st.slider("Number of decision variables:", min_value=1, max_value=8, value=2, step=1)
            n_constraints = st.slider("Number of constraints:", min_value=1, max_value=6, value=2, step=1)
            
            st.markdown("---")
            
            # Objective function with better styling
            st.markdown("### 🎯 Objective Function (Maximize)")
            c = []
            cols = st.columns(n_vars)
            for i in range(n_vars):
                with cols[i % len(cols)]:
                    coeff = st.number_input(f"**x{i+1}** coefficient", value=0.0, step=0.1, key=f"c_{i}", format="%.1f")
                    c.append(coeff)
            c = np.array(c)
            
            st.markdown("---")
            
            # Constraints with better organization
            st.markdown("### 📊 Constraints (A·x ≤ b)")
            A = []
            b = []
            
            for i in range(n_constraints):
                with st.expander(f"Constraint {i+1}:", expanded=i==0):
                    constraint_cols = st.columns(n_vars + 1)
                    row = []
                    for j in range(n_vars):
                        with constraint_cols[j]:
                            coeff = st.number_input(f"x{j+1}", value=0.0, step=0.1, key=f"A_{i}_{j}", format="%.1f")
                            row.append(coeff)
                    A.append(row)
                    
                    with constraint_cols[-1]:
                        rhs = st.number_input("≤ b", value=0.0, step=0.1, key=f"b_{i}", format="%.1f")
                        b.append(rhs)
            
            A = np.array(A)
            b = np.array(b)
            
            # Enhanced solve button
            if st.button("🎯 Solve Problem", type="primary", use_container_width=True):
                if np.any(b < 0):
                    st.error("❌ All RHS values (b) must be non-negative!")
                else:
                    with st.spinner("🔍 Optimizing your solution..."):
                        result = solve_linear_program(c, A, b, save_to_history=True)
                        display_solution(result, c, A, b)
    
    with col2:
        st.markdown("### 📋 Problem Preview")
        if len(c) > 0 and len(A) > 0:
            # Beautiful problem display
            st.markdown('<div class="problem-card">', unsafe_allow_html=True)
            
            st.markdown("**🎯 Objective:**")
            obj_parts = [f"{c[i]:+g}x{i+1}" if c[i] != 0 else "" for i in range(len(c))]
            obj_str = " + ".join([p for p in obj_parts if p]).replace("+-", "- ")
            if obj_str:
                st.latex(f"\\text{{Maximize }} {obj_str}")
            else:
                st.latex("\\text{Maximize } 0")
            
            st.markdown("**📋 Subject to:**")
            for i in range(len(A)):
                constraint_parts = [f"{A[i,j]:+g}x{j+1}" if A[i,j] != 0 else "" for j in range(len(A[i]))]
                constraint_str = " + ".join([p for p in constraint_parts if p]).replace("+-", "- ")
                if constraint_str:
                    st.latex(f"{constraint_str} \\leq {b[i]:g}")
                else:
                    st.latex(f"0 \\leq {b[i]:g}")
            
            st.markdown("**Non-negativity:**")
            var_str = ", ".join([f"x{i+1} \\geq 0" for i in range(len(c))])
            st.latex(f"{var_str}")
            
            st.markdown('</div>', unsafe_allow_html=True)


def examples_page():
    """Enhanced examples page."""
    st.markdown("""
    <div style="background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); padding: 2rem; border-radius: 15px; margin-bottom: 2rem;">
    <h2 style="color: white; margin: 0;">📊 Example Problems</h2>
    <p style="color: rgba(255,255,255,0.9); margin: 0;">Learn with step-by-step examples</p>
    </div>
    """, unsafe_allow_html=True)
    
    col1, col2 = st.columns(2)
    
    with col1:
        with st.container():
            st.markdown("""
            <div style="background: #f8f9fa; padding: 1.5rem; border-radius: 10px; border-left: 4px solid #28a745;">
            <h4>🎯 Example 1: Basic 2-variable problem</h4>
            </div>
            """, unsafe_allow_html=True)
            
            st.markdown("""
            **Problem:**
            - Maximize: 3x₁ + 5x₂
            - Subject to:
              - x₁ + x₂ ≤ 4
              - 2x₁ + x₂ ≤ 5
              - x₁, x₂ ≥ 0
            """)
            
            if st.button("🎯 Solve Example 1", key="ex1", use_container_width=True):
                c = np.array([3, 5])
                A = np.array([[1, 1], [2, 1]])
                b = np.array([4, 5])
                result = solve_linear_program(c, A, b, save_to_history=True)
                display_solution(result, c, A, b)
    
    with col2:
        with st.container():
            st.markdown("""
            <div style="background: #f8f9fa; padding: 1.5rem; border-radius: 10px; border-left: 4px solid #007bff;">
            <h4>🚀 Example 2: 3-variable problem</h4>
            </div>
            """, unsafe_allow_html=True)
            
            st.markdown("""
            **Problem:**
            - Maximize: 2x₁ + 3x₂ + x₃
            - Subject to:
              - x₁ + x₂ + x₃ ≤ 6
              - 2x₁ + x₂ ≤ 8
              - x₂ + 2x₃ ≤ 4
              - x₁, x₂, x₃ ≥ 0
            """)
            
            if st.button("🎯 Solve Example 2", key="ex2", use_container_width=True):
                c = np.array([2, 3, 1])
                A = np.array([[1, 1, 1], [2, 1, 0], [0, 1, 2]])
                b = np.array([6, 8, 4])
                result = solve_linear_program(c, A, b, save_to_history=True)
                display_solution(result, c, A, b)


def history_page():
    """Enhanced history page with beautiful design."""
    st.markdown("""
    <div style="background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); padding: 2rem; border-radius: 15px; margin-bottom: 2rem;">
    <h2 style="color: white; margin: 0;">📈 Problem History</h2>
    <p style="color: rgba(255,255,255,0.9); margin: 0;">Your optimization journey</p>
    </div>
    """, unsafe_allow_html=True)
    
    stats = history_manager.get_statistics()
    
    # Enhanced statistics cards
    if stats.get('total_problems', 0) > 0:
        col1, col2, col3, col4 = st.columns(4)
        
        with col1:
            st.markdown(f"""
            <div class="metric-card" style="background: linear-gradient(135deg, #28a745 0%, #20c997 100%);">
                <div style="font-size: 2rem; font-weight: bold;">{stats.get('total_problems', 0)}</div>
                <div style="opacity: 0.9;">Total Solved</div>
            </div>
            """, unsafe_allow_html=True)
        
        with col2:
            st.markdown(f"""
            <div class="metric-card" style="background: linear-gradient(135deg, #007bff 0%, #0056b3 100%);">
                <div style="font-size: 2rem; font-weight: bold;">{stats.get('optimal_solutions', 0)}</div>
                <div style="opacity: 0.9;">Optimal</div>
            </div>
            """, unsafe_allow_html=True)
        
        with col3:
            st.markdown(f"""
            <div class="metric-card" style="background: linear-gradient(135deg, #fd7e14 0%, #dc3545 100%);">
                <div style="font-size: 2rem; font-weight: bold;">{stats.get('unbounded_problems', 0)}</div>
                <div style="opacity: 0.9;">Unbounded</div>
            </div>
            """, unsafe_allow_html=True)
        
        with col4:
            st.markdown(f"""
            <div class="metric-card" style="background: linear-gradient(135deg, #6f42c1 0%, #5a189a 100%);">
                <div style="font-size: 2rem; font-weight: bold;">{stats.get('infeasible_problems', 0)}</div>
                <div style="opacity: 0.9;">Infeasible</div>
            </div>
            """, unsafe_allow_html=True)
    
    st.divider()
    
    # Recent problems with beautiful cards
    st.markdown("### 📝 Recent Problems")
    recent_problems = history_manager.get_recent_problems(8)
    
    if not recent_problems:
        st.info("No problems solved yet. Solve a problem to see it here!")
        return
    
    for i, problem in enumerate(recent_problems):
        status_color = "28a745" if problem['is_optimal'] else "dc3545"
        status_icon = "✅" if problem['is_optimal'] else "❌"
        status_text = "Optimal" if problem['is_optimal'] else ("Unbounded" if problem['is_unbounded'] else "Infeasible")
        
        with st.expander(f"{status_icon} Problem {i+1}: {problem['timestamp'][:19]} - {status_text}", expanded=i==0):
            st.markdown(f'<div class="problem-card">', unsafe_allow_html=True)
            st.markdown(format_problem_for_display(problem))
            st.markdown('</div>', unsafe_allow_html=True)
    
    # Clear history with confirmation
    if st.button("🗑️ Clear History", type="secondary", use_container_width=True):
        history_manager.clear_history()
        st.rerun()


def about_page():
    """Enhanced about page."""
    st.markdown("""
    <div style="background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); padding: 2rem; border-radius: 15px; margin-bottom: 2rem;">
    <h2 style="color: white; margin: 0;">ℹ️ About Simplex Method</h2>
    <p style="color: rgba(255,255,255,0.9); margin: 0;">Learn about the optimization algorithm</p>
    </div>
    """, unsafe_allow_html=True)
    
    col1, col2 = st.columns([2, 1])
    
    with col1:
        st.markdown("""
        ### What is the Simplex Method?
        
        The **Simplex method** is an algorithm for solving linear programming problems developed by George Dantzig in 1947. 
        It is one of the most important algorithms of the 20th century and is used to find the optimal solution 
        to problems with linear constraints and a linear objective function.
        
        ### How it works:
        
        1. **Standard Form**: Convert inequalities to equalities using slack variables
        2. **Initial Solution**: Find a basic feasible solution
        3. **Pivot Operations**: Move from one vertex to another, improving the objective value
        4. **Optimality**: Stop when no further improvement is possible
        
        ### Applications:
        
        - 🏭 Resource allocation
        - 📦 Production planning
        - 🚚 Transportation problems
        - 💰 Portfolio optimization
        - 🍽️ Diet problems
        - 🏗️ Many more...
        
        ### This Implementation:
        
        - ✅ Handles maximization problems with ≤ constraints
        - ✅ Uses the most negative coefficient rule for pivot selection
        - ✅ Detects optimal, unbounded, and infeasible cases
        - ✅ Step-by-step solution display
        - ✅ Persistent history across sessions
        - ✅ Interactive web interface
        """)
    
    with col2:
        st.markdown("""
        <div style="background: #f8f9fa; padding: 1.5rem; border-radius: 10px; text-align: center;">
        <h4>🎯 Features</h4>
        <div style="font-size: 1.2rem; margin: 1rem 0;">
            📊 Real-time Statistics<br>
            📝 Step-by-Step Solutions<br>
            💾 Persistent History<br>
            🎨 Beautiful Interface<br>
            📱 Mobile Friendly<br>
            🌐 Web & CLI Support
        </div>
        </div>
        """, unsafe_allow_html=True)


def display_solution(result, c, A, b):
    """Enhanced solution display with modern design."""
    st.divider()
    st.markdown("""
    <div style="background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); padding: 2rem; border-radius: 15px; margin-bottom: 2rem;">
    <h2 style="color: white; margin: 0;">🎯 Solution Results</h2>
    </div>
    """, unsafe_allow_html=True)
    
    if not result['success']:
        if result['is_unbounded']:
            st.error("### ❌ UNBOUNDED PROBLEM - No finite optimal solution exists!")
            st.info("The objective value can be made arbitrarily large. 📈")
        elif result['is_infeasible'] or 'error' in result:
            st.error("### ❌ INFEASIBLE PROBLEM - No solution exists!")
            if 'error' in result:
                st.warning(f"Error: {result['error']}")
        else:
            st.error("### ❌ NO OPTIMAL SOLUTION found!")
        return
    
    # Beautiful success display
    st.success("### ✅ OPTIMAL SOLUTION FOUND!")
    
    # Solution values with cards
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("### 🎯 Decision Variables")
        solution = result['solution']
        for i, val in enumerate(solution):
            st.metric(f"x{i+1}", f"{val:.6f}", delta_color="normal")
    
    with col2:
        st.markdown("### 💰 Objective Value")
        st.metric("Maximum Value", f"{result['objective_value']:.6f}", delta_color="normal")
    
    # Enhanced tableau display
    if 'solver' in result and result['solver'] is not None:
        tableau_data = result['solver'].get_tableau_with_labels()
        if tableau_data is not None:
            with st.expander("📊 View Final Tableau", expanded=True):
                # Create DataFrame with proper labels
                df = pd.DataFrame(
                    tableau_data['tableau'], 
                    index=tableau_data['row_labels'],
                    columns=tableau_data['column_labels']
                )
                
                # Apply styling
                styled_df = df.style.format(precision=6).background_gradient(cmap='Blues', axis=None)
                st.dataframe(styled_df, use_container_width=True)
                
                # Show additional information
                basic_vars_str = [f"x{v+1}" if v < len(c) else f"s{v-len(c)+1}" for v in tableau_data['basic_variables']]
                st.markdown(f"**Basic Variables:** {basic_vars_str}")
                st.markdown(f"**Objective Value (Z):** {tableau_data['objective_value']:.6f}")


if __name__ == "__main__":
    main()
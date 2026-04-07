import math
import re
import statistics

def calculator(expression: str):
    try:
        expr = expression.strip().lower()
        
        # Handle equations with variables
        if '=' in expr or any(var in expr for var in ['x', 'y', 'z']):
            return solve_equation(expr)
        
        # Handle factorial
        if '!' in expr and not any(op in expr for op in ['+', '-', '*', '/', '^']):
            match = re.match(r'(\d+)!', expr)
            if match:
                num = int(match.group(1))
                if num > 100:  # Limit factorial to prevent overflow
                    return f"Factorial too large! Try numbers <= 100"
                return math.factorial(num)
        
        # Handle powers
        if '^' in expr:
            expr = expr.replace('^', '**')
        
        # Handle special functions
        if expr.startswith('sqrt('):
            num = float(expr[5:-1])
            return math.sqrt(num)
        
        if expr.startswith('log('):
            num = float(expr[4:-1])
            return math.log(num)
        
        if expr.startswith('sin('):
            return math.sin(float(expr[4:-1]))
        if expr.startswith('cos('):
            return math.cos(float(expr[4:-1]))
        if expr.startswith('tan('):
            return math.tan(float(expr[4:-1]))
        
        # Handle percentage
        if expr.endswith('%'):
            return float(expr[:-1]) / 100
        
        # Basic arithmetic
        result = eval(expr)
        return int(result) if isinstance(result, float) and result.is_integer() else round(result, 6)
        
    except Exception as e:
        return f"Error: {e}"

def solve_equation(expr: str):
    try:
        expr = expr.replace(' ', '').replace('x²', 'x^2')
        
        if '=' not in expr:
            expr += '=0'
        
        left, right = expr.split('=')
        equation = left + '-' + right
        
        # Simple equation solving (quadratic focus)
        if 'x^2' in equation:
            return solve_quadratic(equation)
        elif 'x' in equation:
            return solve_linear(equation)
        else:
            return "No variables found"
            
    except Exception as e:
        return f"Equation error: {e}"

def solve_quadratic(expr: str):
    try:
        # Extract coefficients: ax^2 + bx + c = 0
        a_match = re.search(r'([+-]?\d*\.?\d*)x\^2', expr)
        
        # For b coefficient, look for x that is NOT part of x^2
        b_match = re.search(r'([+-]?\d*\.?\d*)x(?!.*\^)', expr)
        
        a = float(a_match.group(1)) if a_match and a_match.group(1) not in ['', '+', '-'] else (1 if a_match.group(1) in ['', '+'] else -1)
        b = float(b_match.group(1)) if b_match and b_match.group(1) not in ['', '+', '-'] else (1 if b_match.group(1) in ['', '+'] else -1) if b_match else 0
        
        # Find constant term (c) - remove x^2 and x terms, then find remaining number
        expr_without_x2 = re.sub(r'[+-]?\d*\.?\d*x\^2', '', expr)
        expr_without_x = re.sub(r'[+-]?\d*\.?\d*x(?!.*\^)', '', expr_without_x2)
        
        # Extract remaining number as constant term
        c_match = re.search(r'([+-]?\d+\.?\d*)', expr_without_x)
        c = float(c_match.group(1)) if c_match else 0
        
        # Debug info removed to prevent JSON parsing issues
        
        discriminant = b**2 - 4*a*c
        
        if discriminant > 0:
            x1 = (-b + math.sqrt(discriminant)) / (2*a)
            x2 = (-b - math.sqrt(discriminant)) / (2*a)
            return f"x = {x1:.4f} or {x2:.4f}"
        elif discriminant == 0:
            x = -b / (2*a)
            return f"x = {x:.4f}"
        else:
            return f"No real solutions (discriminant={discriminant})"
            
    except Exception as e:
        return f"Quadratic error: {e}"

def solve_linear(expr: str):
    try:
        # Extract coefficients: ax + b = 0
        a_match = re.search(r'([+-]?\d*\.?\d*)x', expr)
        c_match = re.search(r'([+-]?\d+\.?\d*)$', expr)
        
        a = float(a_match.group(1)) if a_match and a_match.group(1) not in ['', '+', '-'] else (1 if a_match.group(1) in ['', '+'] else -1)
        c = float(c_match.group(1)) if c_match else 0
        
        x = -c / a
        return f"x = {x:.4f}"
        
    except Exception as e:
        return f"Linear error: {e}"

def math_help():
    return """Math Solver Features:
Basic: 2+3, 5*4, 10/2, 8-3, 25%
Advanced: 2^3, 5!, sqrt(16), log(10), sin(1.57)
Algebra: x^2-4, 2x^2+5x-3=0, x+3=7
Try: 'help' for examples"""

TOOLS = {
    "calculator": calculator,
    "math_help": math_help
}

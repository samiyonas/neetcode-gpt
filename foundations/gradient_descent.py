import sympy as sp

class Solution:
    def get_minimizer(self, iterations: int, learning_rate: float, init: int) -> float:
        # Objective function: f(x) = x^2
        # Derivative:         f'(x) = 2x
        # Update rule:        x = x - learning_rate * f'(x)
        # Round final answer to 5 decimal places
        x = sp.Symbol('x')
        f = x**2
        df = sp.diff(f, x)

        for _ in range(iterations):
            gradient = float(df.subs(x, init).evalf())
            init = init - (learning_rate * gradient)
        
        return round(init, 5)

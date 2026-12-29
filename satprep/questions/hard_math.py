"""Original Module-2-style items that replace selected HARD branches."""
from fractions import Fraction

from .base import build_choices, fmt_number

PROFILE = dict(reasoning_steps=3, decision_points=2, representation_translation=False,
               concept_interaction=True, distractor_quality=2, information_density=1,
               computation_burden=1, directness=2, constraint_complexity=True)


def _item(rng, prompt, answer, wrongs, explanation):
    choices, idx = build_choices(rng, fmt_number(answer), [fmt_number(w) for w in [*wrongs, answer + 1, answer + 2, answer + 3]])
    return {"prompt": prompt, "choices": list(choices), "answer_index": idx,
            "explanation": explanation, "difficulty_profile": dict(PROFILE)}


def no_solution(rng):
    m, p, q = rng.randint(2, 6), rng.randint(2, 9), rng.randint(1, 9)
    n, r = m * p, m * q + rng.randint(1, 9)
    return _item(rng, f"In the equation {m}(kx + {q}) = {n}x + {r}, k is a constant. "
                 "If the equation has no solution, what is the value of k?",
                 p, [n, n - m, -p, Fraction(r, q)],
                 f"No solution needs equal x-coefficients ({m}k = {n}) and unequal constants. k = {p}.")


def infinite_system(rng):
    a, b = rng.sample(range(2, 10), 2)
    c, k = rng.randint(3, 15), rng.randint(2, 5)
    return _item(rng, f"The system {a}x + {b}y = {c} and px + {k*b}y = r, where p and r are "
                 "constants, has infinitely many solutions. What is the value of p + r?",
                 k * (a + c), [a + c, k * a, k * c, k * a + c],
                 f"The second equation is {k} times the first: p = {k*a}, r = {k*c}.")


def one_solution(rng):
    s, t = rng.randint(2, 7), rng.randint(2, 7)
    a, c = s, s * t * t
    b = 2 * s * t
    return _item(rng, f"In the equation {a}x² + bx + {c} = 0, b is a positive constant. "
                 "If the equation has exactly one real solution, what is the value of b?",
                 b, [s * t, 4 * s * t, b * b, a + c],
                 f"Set b² − 4({a})({c}) = 0, so b² = {b*b} and b = {b}.")


def exponential(rng):
    a, g = rng.randint(2, 9), rng.randint(2, 5)
    v2, v4 = a * g**2, a * g**4
    return _item(rng, f"The function f is exponential with a positive base. If f(2) = {v2} "
                 f"and f(4) = {v4}, what is the value of f(0)?",
                 a, [g, a * g, 2 * v2 - v4, Fraction(v2, 2)],
                 f"f(4)/f(2) = {g*g}, so the base is {g} and f(0) = {v2}/{g*g} = {a}.")


def chained_percent(rng):
    p, r = rng.choice([20, 40, 60, 80]), rng.choice([10, 25, 30, 50])
    ans = Fraction((100 + p) * (100 - r), 100)
    return _item(rng, f"The number x is {p}% greater than y, and y is {r}% less than z, "
                 "where z > 0. x is what percent of z?",
                 ans, [100 + p - r, 100 + p, 100 - r, abs(ans - 100)],
                 f"x = {(100+p)/100}y and y = {(100-r)/100}z, so x is {fmt_number(ans)}% of z.")


def scaled_circle(rng):
    h, k = rng.randint(1, 6), rng.randint(1, 6)
    r, m = rng.randint(3, 9), rng.randint(2, 4)
    const = m * (h*h + k*k - r*r)
    tail = f"+ {const}" if const >= 0 else f"− {-const}"
    return _item(rng, f"The graph of {m}x² + {m}y² − {2*m*h}x − {2*m*k}y {tail} = 0 is a circle "
                 "in the xy-plane. What is the radius of the circle?",
                 r, [r * r, m * r, 2 * r, r + 1],
                 f"Divide by {m}, then complete the square: r² = {r*r}.")


HARD = {"linear_equations_1v": no_solution, "systems_linear": infinite_system,
        "nonlinear_equations": one_solution, "nonlinear_functions": exponential,
        "percentages": chained_percent, "circles": scaled_circle}


def upgrade(generators):
    def wrap(base, hard):
        return lambda rng, d: hard(rng) if d == "hard" else base(rng, d)
    return {s: wrap(g, HARD[s]) if s in HARD else g for s, g in generators.items()}
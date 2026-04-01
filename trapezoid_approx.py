import argparse
import ast
import math
from typing import Callable

_ALLOWED_NAMES = {
    name: getattr(math, name)
    for name in dir(math)
    if not name.startswith("_")
}
_ALLOWED_NAMES.update({"x": 0.0, "abs": abs})

_ALLOWED_AST_NODES = (
    ast.Expression,
    ast.BinOp,
    ast.UnaryOp,
    ast.Call,
    ast.Name,
    ast.Load,
    ast.Constant,
    ast.Add,
    ast.Sub,
    ast.Mult,
    ast.Div,
    ast.Pow,
    ast.Mod,
    ast.FloorDiv,
    ast.UAdd,
    ast.USub,
)


def _compile_formula(formula: str) -> Callable[[float], float]:
    tree = ast.parse(formula, mode="eval")

    for node in ast.walk(tree):
        if not isinstance(node, _ALLOWED_AST_NODES):
            raise ValueError(f"Unsupported expression element: {type(node).__name__}")

        if isinstance(node, ast.Name) and node.id not in _ALLOWED_NAMES:
            raise ValueError(f"Unknown name in expression: {node.id}")

        if isinstance(node, ast.Call):
            if not isinstance(node.func, ast.Name) or node.func.id not in _ALLOWED_NAMES:
                raise ValueError("Only math function calls are allowed")

    compiled = compile(tree, "<formula>", "eval")

    def g(x: float) -> float:
        scope = dict(_ALLOWED_NAMES)
        scope["x"] = x
        return float(eval(compiled, {"__builtins__": {}}, scope))

    return g


def trapezoid_approx(f: Callable[[float], float], a: float, b: float, n: int) -> float:
    if n <= 0:
        raise ValueError("n must be a positive integer")

    h = (b - a) / float(n)
    s = (f(a) + f(b)) / 2.0
    for i in range(1, n):
        s += f(a + i * h)
    return s * h


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Numerically integrate f(x) on [a, b] using the trapezoidal rule."
    )
    parser.add_argument("formula", help='Expression in x, e.g. "x*sin(x)**4"')
    parser.add_argument("a", type=float, help="Lower bound")
    parser.add_argument("b", type=float, help="Upper bound")
    parser.add_argument(
        "n",
        nargs="?",
        type=int,
        default=10,
        help="Number of intervals (default: 10)",
    )
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    f = _compile_formula(args.formula)
    result = trapezoid_approx(f, args.a, args.b, args.n)
    print(result)


if __name__ == "__main__":
    main()

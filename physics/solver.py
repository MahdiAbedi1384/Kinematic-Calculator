from sympy import symbols, Eq, solve, N, simplify


class TwoUnknownSolver:
    """Solve two unknowns safely using sympy, filtering for physical solutions (e.g., t >= 0)."""

    def solve(self, values):
        x, x0, v, v0, a, t = symbols('x x0 v v0 a t')
        symbols_map = {'x': x, 'x0': x0, 'v': v, 'v0': v0, 'a': a, 't': t}

        eqs = [
            Eq(v, v0 + a * t),
            Eq(x, x0 + v0 * t + 0.5 * a * t ** 2),
            Eq(v ** 2, v0 ** 2 + 2 * a * (x - x0))
        ]

        known_values = {symbols_map[k]: v for k, v in values.items() if v is not None}
        unknowns_sym = [symbols_map[k] for k, v in values.items() if v is None]

        default_values = values.copy()

        if len(unknowns_sym) != 2 or len(known_values) < 4:
            return default_values

        valid_solution = None

        try:
            simplified_eqs = [eq.subs(known_values) for eq in eqs]

            results = solve(simplified_eqs, unknowns_sym, dict=True, set=True)

            if not results:
                return default_values

            solutions_list = list(results)

            for solution in solutions_list:
                is_valid = True
                current_result = {}

                for unknown_sym in unknowns_sym:
                    val = simplify(solution.get(unknown_sym))

                    if val is not None:
                        if val.is_real == False:
                            is_valid = False
                            break

                        numerical_val = float(N(val))

                        if unknown_sym == t and numerical_val < -1e-9:
                            is_valid = False
                            break

                        current_result[unknown_sym] = numerical_val
                    else:
                        is_valid = False
                        break

                if is_valid:
                    valid_solution = current_result
                    break

            if valid_solution:
                final_values = default_values
                for k, sym in symbols_map.items():
                    if sym in valid_solution:
                        final_values[k] = valid_solution[sym]
                return final_values

            else:
                return default_values

        except Exception as e:
            return default_values
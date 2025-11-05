class Kinematics:
    """Handles kinematic calculations for single unknowns."""

    # ==== Single unknown solvers ====

    def solve_x(self, x0=None, v0=None, a=None, t=None, x=None, v=None): # x و v اضافی را برای سازگاری می پذیرد
        # x = x0 + v0*t + 0.5*a*t**2
        if x0 is not None and v0 is not None and a is not None and t is not None:
            return x0 + v0 * t + 0.5 * a * t ** 2
        return None

    def solve_x0(self, x=None, v0=None, a=None, t=None, x0=None, v=None): # x0 و v اضافی را برای سازگاری می پذیرد
        # x0 = x - (v0*t + 0.5*a*t**2)
        if x is not None and v0 is not None and a is not None and t is not None:
            return x - (v0 * t + 0.5 * a * t ** 2)
        return None

    # حل v (سرعت نهایی)
    def solve_v(self, v0=None, a=None, t=None, x=None, x0=None, v=None):
        # v = v0 + a*t
        if v0 is not None and a is not None and t is not None:
            return v0 + a * t
        return None

    # حل v0 (سرعت اولیه)
    def solve_v0(self, v=None, a=None, t=None, x=None, x0=None, v0=None): # v0 اضافی را برای سازگاری می پذیرد
        if v is not None and a is not None and t is not None:
            return v - a * t

        if x is not None and x0 is not None and a is not None and t is not None and t != 0:
            return (x - x0 - 0.5 * a * t ** 2) / t
        return None

    # حل a (شتاب)
    def solve_a(self, v=None, v0=None, t=None, x=None, x0=None, a=None): # a اضافی را برای سازگاری می پذیرد
        if v is not None and v0 is not None and t is not None and t != 0:
            return (v - v0) / t

        if x is not None and x0 is not None and v0 is not None and t is not None and t != 0:
            return 2 * (x - x0 - v0 * t) / (t ** 2)
        return None

    def solve_t(self, v=None, v0=None, a=None, x=None, x0=None, t=None): # t اضافی را برای سازگاری می پذیرد
        if v is not None and v0 is not None and a is not None and a != 0:
            return (v - v0) / a
        if a == 0:
            if x is not None and x0 is not None and v0 is not None:
                if v0 != 0:
                    return (x - x0) / v0
                if v0 == 0 and x == x0:
                    return 0.0
        return None

    # ==== Dispatcher ====
    def calculate(self, values: dict):
        """Determine unknowns and calculate them."""
        clean_values = {}
        for k, v in values.items():
            try:
                clean_values[k] = float(v) if v not in [None, '', ' '] else None
            except:
                clean_values[k] = None

        unknowns = [k for k, v in clean_values.items() if v is None]

        if len(unknowns) == 0:
            return clean_values, unknowns

        elif len(unknowns) == 1:
            unknown = unknowns[0]
            method = getattr(self, f"solve_{unknown}", None)
            if method:
                params = {k: clean_values[k] for k in ['x', 'x0', 'v', 'v0', 'a', 't'] if
                          clean_values.get(k) is not None}
                try:
                    result = method(**params)
                    if result is not None:
                        clean_values[unknown] = result
                except:
                    clean_values[unknown] = None
            return clean_values, unknowns

        elif len(unknowns) == 2:
            from physics.solver import TwoUnknownSolver
            solver = TwoUnknownSolver()
            solved = solver.solve(clean_values)
            clean_values.update(solved)
            return clean_values, unknowns

        else:
            return clean_values, unknowns
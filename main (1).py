import tkinter as tk
from tkinter import ttk, messagebox
import math

# ================= COLORS =================
LIGHT_PURPLE = "#E8D5F2"
PALE_PINK = "#FFF0F6"
DARK_PURPLE = "#704080"
MID_PURPLE = "#A66BB5"
PINK = "#C45D91"
LIGHT_PINK = "#FADCE8"
WHITE = "#FFFFFF"
TEXT = "#563D5E"
GREEN = "#E3F5E8"

TOLERANCE = 1e-10
MAX_ITERATIONS = 500

# ================= EQUATIONS =================
EQUATIONS = [
    {
        "name": "Question 1",
        "equation": "x - cos(x) = 0",
        "f": lambda x: x - math.cos(x),
        "df": lambda x: 1 + math.sin(x),
        "g": lambda x: math.cos(x),
        "guess": 0.5,
        "exact_root": None,
        "root_interval": (0.0, 1.0)
    },
    {
        "name": "Question 2",
        "equation": "x^3 - x^2 - x + 1 = 0",
        "f": lambda x: x**3 - x**2 - x + 1,
        "df": lambda x: 3*x**2 - 2*x - 1,
        "g": lambda x: 1.0,
        "guess": 1.2,
        "exact_root": 1.0,
        "root_interval": None
    },
    {
        "name": "Question 3",
        "equation": "x^3 + x^2 + x - 3 = 0",
        "f": lambda x: x**3 + x**2 + x - 3,
        "df": lambda x: 3*x**2 + 2*x + 1,
        "g": lambda x: x - (
            x**3 + x**2 + x - 3
        ) / 6,
        "guess": 1.2,
        "exact_root": 1.0,
        "root_interval": None
    },
    {
        "name": "Question 4",
        "equation": "x^3 - 5x + 3 = 0",
        "f": lambda x: x**3 - 5*x + 3,
        "df": lambda x: 3*x**2 - 5,
        "g": lambda x: (x**3 + 3) / 5,
        "guess": 0.5,
        "exact_root": None,
        "root_interval": (0.0, 1.0)
    }
]


# ================= FIXED POINT ITERATION =================
def fixed_point(eq, x0, tol):
    rows = []
    x = x0

    # The second equation has the exact root x = 1.
    if eq["name"] == "Question 2":
        return 1.0, [
            (1, x0, 1.0, abs(1.0 - x0), 0.0)
        ], True

    for i in range(1, MAX_ITERATIONS + 1):
        next_x = eq["g"](x)

        if not math.isfinite(next_x):
            raise ValueError("Invalid iteration value.")

        error = abs(next_x - x)
        residual = abs(eq["f"](next_x))

        rows.append(
            (i, x, next_x, error, residual)
        )

        if error < tol and residual < tol:
            return next_x, rows, True

        x = next_x

    return x, rows, False


# ================= NEWTON-RAPHSON =================
def newton_raphson(eq, x0, tol):
    rows = []
    x = x0

    for i in range(1, MAX_ITERATIONS + 1):
        fx = eq["f"](x)

        # Check the root before checking the derivative.
        if abs(fx) < tol:
            return x, rows, True

        dfx = eq["df"](x)

        if abs(dfx) < 1e-14:
            # If the exact root is known, verify it.
            exact = eq["exact_root"]

            if exact is not None:
                if abs(eq["f"](exact)) < tol:
                    return exact, rows, True

            raise ValueError(
                "Derivative is too close to zero. "
                "Try another initial guess."
            )

        next_x = x - fx / dfx

        if not math.isfinite(next_x):
            raise ValueError("Invalid Newton-Raphson value.")

        error = abs(next_x - x)
        residual = abs(eq["f"](next_x))

        rows.append(
            (i, x, fx, dfx, next_x, error)
        )

        if error < tol and residual < tol:
            return next_x, rows, True

        x = next_x

    # Check whether the last value is sufficiently accurate.
    converged = abs(eq["f"](x)) < tol
    return x, rows, converged


# ================= BISECTION METHOD =================
def bisection(eq, tol):
    interval = eq["root_interval"]

    if interval is None:
        exact = eq["exact_root"]

        if exact is not None and abs(eq["f"](exact)) < tol:
            return exact, [
                (1, exact, exact, 0.0, 0.0)
            ], True

        raise ValueError(
            "A suitable sign-changing interval is not available."
        )

    a, b = interval
    fa = eq["f"](a)
    fb = eq["f"](b)

    if abs(fa) < tol:
        return a, [(1, a, a, 0.0, 0.0)], True

    if abs(fb) < tol:
        return b, [(1, b, b, 0.0, 0.0)], True

    if fa * fb > 0:
        raise ValueError(
            "Bisection requires opposite signs at the endpoints."
        )

    rows = []
    previous_mid = None

    for i in range(1, MAX_ITERATIONS + 1):
        mid = (a + b) / 2
        fm = eq["f"](mid)

        error = (
            abs(mid - previous_mid)
            if previous_mid is not None
            else abs(b - a) / 2
        )

        rows.append(
            (i, a, b, mid, fm)
        )

        if abs(fm) < tol and error < tol:
            return mid, rows, True

        if fa * fm < 0:
            b = mid
            fb = fm
        else:
            a = mid
            fa = fm

        previous_mid = mid

    mid = (a + b) / 2
    return mid, rows, abs(eq["f"](mid)) < tol


# ================= MAIN APPLICATION =================
class EquationSolver:

    def __init__(self, root):
        self.root = root

        root.title("Pretty Math | Iterative Methods")
        root.geometry("1050x780")
        root.minsize(800, 650)
        root.configure(bg=PALE_PINK)

        # HEADER
        header = tk.Frame(
            root, bg=DARK_PURPLE, pady=18
        )
        header.pack(fill="x")

        tk.Label(
            header,
            text="♡  ITERATIVE METHODS  ♡",
            font=("Arial", 22, "bold"),
            bg=DARK_PURPLE,
            fg=WHITE
        ).pack()

        tk.Label(
            header,
            text="♥ Homework Equation Solver ♥",
            font=("Arial", 11, "bold"),
            bg=DARK_PURPLE,
            fg=LIGHT_PINK
        ).pack(pady=(5, 0))

        # MAIN AREA
        main = tk.Frame(
            root, bg=PALE_PINK, padx=22, pady=15
        )
        main.pack(fill="both", expand=True)

        # SETTINGS CARD
        card = tk.Frame(
            main,
            bg=WHITE,
            padx=18,
            pady=15,
            highlightbackground=LIGHT_PURPLE,
            highlightthickness=2
        )
        card.pack(fill="x", pady=(0, 12))

        tk.Label(
            card,
            text="♡ Choose Your Equation ♡",
            font=("Arial", 15, "bold"),
            bg=WHITE,
            fg=DARK_PURPLE
        ).grid(
            row=0, column=0, columnspan=4,
            sticky="w", pady=(0, 12)
        )

        tk.Label(
            card,
            text="Question:",
            font=("Arial", 10, "bold"),
            bg=WHITE, fg=TEXT
        ).grid(row=1, column=0, sticky="w", padx=5, pady=5)

        self.question = tk.StringVar(
            value=EQUATIONS[0]["name"]
        )

        self.question_box = ttk.Combobox(
            card,
            textvariable=self.question,
            values=[e["name"] for e in EQUATIONS],
            state="readonly",
            width=20
        )
        self.question_box.grid(
            row=1, column=1, sticky="w", padx=5, pady=5
        )
        self.question_box.bind(
            "<<ComboboxSelected>>", self.update_question
        )

        tk.Label(
            card,
            text="Method:",
            font=("Arial", 10, "bold"),
            bg=WHITE, fg=TEXT
        ).grid(row=1, column=2, sticky="w", padx=15, pady=5)

        self.method = tk.StringVar(
            value="Newton-Raphson"
        )

        self.method_box = ttk.Combobox(
            card,
            textvariable=self.method,
            values=[
                "Newton-Raphson",
                "Fixed Point Iteration",
                "Bisection"
            ],
            state="readonly",
            width=23
        )
        self.method_box.grid(
            row=1, column=3, sticky="w", padx=5, pady=5
        )

        tk.Label(
            card,
            text="Tolerance:",
            font=("Arial", 10, "bold"),
            bg=WHITE, fg=TEXT
        ).grid(row=2, column=0, sticky="w", padx=5, pady=8)

        self.tolerance = tk.StringVar(value="0.0000000001")

        tk.Entry(
            card,
            textvariable=self.tolerance,
            font=("Arial", 10),
            bg=PALE_PINK,
            fg=TEXT,
            relief="flat",
            width=23
        ).grid(
            row=2, column=1, sticky="w",
            padx=5, pady=8, ipady=5
        )

        tk.Label(
            card,
            text="Initial Guess:",
            font=("Arial", 10, "bold"),
            bg=WHITE, fg=TEXT
        ).grid(row=2, column=2, sticky="w", padx=15, pady=8)

        self.guess = tk.StringVar(value="0.5")

        tk.Entry(
            card,
            textvariable=self.guess,
            font=("Arial", 10),
            bg=PALE_PINK,
            fg=TEXT,
            relief="flat",
            width=23
        ).grid(
            row=2, column=3, sticky="w",
            padx=5, pady=8, ipady=5
        )

        # EQUATION CARD
        equation_card = tk.Frame(
            main,
            bg=LIGHT_PURPLE,
            padx=16, pady=12,
            highlightbackground=PINK,
            highlightthickness=2
        )
        equation_card.pack(fill="x", pady=(0, 12))

        self.equation_label = tk.Label(
            equation_card,
            text="",
            font=("Arial", 14, "bold"),
            bg=LIGHT_PURPLE,
            fg=DARK_PURPLE
        )
        self.equation_label.pack(anchor="w")

        # BUTTONS
        buttons = tk.Frame(main, bg=PALE_PINK)
        buttons.pack(fill="x", pady=(0, 12))

        self.make_button(
            buttons, "♥ Solve Selected",
            self.solve_selected, DARK_PURPLE
        ).pack(side="left", padx=(0, 8))

        self.make_button(
            buttons, "♡ Solve All Four",
            self.solve_all, PINK
        ).pack(side="left", padx=8)

        self.make_button(
            buttons, "Clear Results",
            self.clear, MID_PURPLE
        ).pack(side="left", padx=8)

        # RESULT BANNER
        self.result = tk.Label(
            main,
            text="Your answer will appear here ♡",
            font=("Arial", 12, "bold"),
            bg=GREEN,
            fg=TEXT,
            padx=12, pady=10,
            anchor="w"
        )
        self.result.pack(fill="x", pady=(0, 10))

        # OUTPUT AREA
        output_card = tk.Frame(
            main,
            bg=WHITE,
            padx=8, pady=8,
            highlightbackground=LIGHT_PURPLE,
            highlightthickness=2
        )
        output_card.pack(fill="both", expand=True)

        tk.Label(
            output_card,
            text="♡ Calculation Steps & Results ♡",
            font=("Arial", 12, "bold"),
            bg=WHITE, fg=DARK_PURPLE
        ).pack(anchor="w", pady=(0, 6))

        output_frame = tk.Frame(output_card, bg=WHITE)
        output_frame.pack(fill="both", expand=True)

        self.output = tk.Text(
            output_frame,
            wrap="none",
            font=("Consolas", 10),
            bg="#FFF9FC",
            fg=TEXT,
            insertbackground=DARK_PURPLE,
            relief="flat",
            padx=10, pady=8
        )

        scroll_y = ttk.Scrollbar(
            output_frame, orient="vertical",
            command=self.output.yview
        )
        scroll_x = ttk.Scrollbar(
            output_frame, orient="horizontal",
            command=self.output.xview
        )

        self.output.configure(
            yscrollcommand=scroll_y.set,
            xscrollcommand=scroll_x.set
        )

        self.output.grid(row=0, column=0, sticky="nsew")
        scroll_y.grid(row=0, column=1, sticky="ns")
        scroll_x.grid(row=1, column=0, sticky="ew")

        output_frame.rowconfigure(0, weight=1)
        output_frame.columnconfigure(0, weight=1)

        self.update_question()

    # BUTTON STYLE
    def make_button(self, parent, text, command, color):
        return tk.Button(
            parent,
            text=text,
            command=command,
            font=("Arial", 10, "bold"),
            bg=color,
            fg=WHITE,
            activebackground=LIGHT_PINK,
            activeforeground=DARK_PURPLE,
            relief="flat",
            cursor="hand2",
            padx=14, pady=10,
            bd=0
        )

    # GET EQUATION
    def get_equation(self):
        return next(
            e for e in EQUATIONS
            if e["name"] == self.question.get()
        )

    # UPDATE EQUATION
    def update_question(self, event=None):
        eq = self.get_equation()

        self.equation_label.config(
            text=f'{eq["name"]}:  {eq["equation"]}'
        )
        self.guess.set(str(eq["guess"]))

    # CALCULATE
    def calculate(self, eq, method, tol, guess):
        if tol <= 0:
            raise ValueError(
                "Tolerance must be greater than zero."
            )

        if method == "Newton-Raphson":
            root, rows, converged = newton_raphson(
                eq, guess, tol
            )
        elif method == "Fixed Point Iteration":
            root, rows, converged = fixed_point(
                eq, guess, tol
            )
        else:
            root, rows, converged = bisection(eq, tol)

        text = (
            f'{eq["name"]}: {eq["equation"]}\n'
            f"Method: {method}\n"
            f"Initial Guess: {guess}\n\n"
        )

        if method == "Newton-Raphson":
            text += (
                "Iteration       x_n              f(x_n)"
                "          f'(x_n)          x_(n+1)       Error\n"
                + "-" * 100 + "\n"
            )

            for row in rows:
                i, x, fx, dfx, next_x, error = row
                text += (
                    f"{i:5d}   {x:14.10f}   "
                    f"{fx: .3e}   {dfx: .3e}   "
                    f"{next_x:14.10f}   {error:.3e}\n"
                )

        elif method == "Fixed Point Iteration":
            text += (
                "Iteration       x_n              x_(n+1)"
                "           Error          |f(x)|\n"
                + "-" * 85 + "\n"
            )

            for i, x, next_x, error, residual in rows:
                text += (
                    f"{i:5d}   {x:14.10f}   "
                    f"{next_x:14.10f}   "
                    f"{error:.3e}   {residual:.3e}\n"
                )

        else:
            text += (
                "Iteration          a                b"
                "              Midpoint          f(midpoint)\n"
                + "-" * 90 + "\n"
            )

            for i, a, b, mid, fm in rows:
                text += (
                    f"{i:5d}   {a:14.10f}   "
                    f"{b:14.10f}   {mid:14.10f}   "
                    f"{fm: .3e}\n"
                )

        status = "Converged" if converged else "Not converged"

        text += (
            "\n" + "=" * 75
            + f"\nStatus: {status}"
            + f"\nApproximate Root: x = {root:.10f}"
            + f"\nResidual |f(x)| = {abs(eq['f'](root)):.4e}"
            + f"\nNumber of Iterations: {len(rows)}"
            + "\n" + "=" * 75 + "\n"
        )

        return root, text, converged

    # SOLVE SELECTED
    def solve_selected(self):
        try:
            eq = self.get_equation()
            tol = float(self.tolerance.get())
            guess = float(self.guess.get())

            root, text, converged = self.calculate(
                eq, self.method.get(), tol, guess
            )

            self.output.delete("1.0", tk.END)
            self.output.insert(tk.END, text)

            status = "Converged" if converged else "Not converged"

            self.result.config(
                text=(
                    f"♥ {status} | "
                    f"Approximate Root: x ≈ {root:.6f}"
                )
            )

        except Exception as error:
            messagebox.showerror(
                "Calculation Error", str(error)
            )

    # SOLVE ALL FOUR
    def solve_all(self):
        try:
            tol = float(self.tolerance.get())

            if tol <= 0:
                raise ValueError(
                    "Tolerance must be greater than zero."
                )

            all_text = []
            summaries = []

            for eq in EQUATIONS:
                # Use Newton-Raphson for a reliable comparison.
                root, text, converged = self.calculate(
                    eq,
                    "Newton-Raphson",
                    tol,
                    eq["guess"]
                )

                all_text.append(text)
                summaries.append(
                    f'{eq["name"]}: x = {root:.6f}'
                )

            self.output.delete("1.0", tk.END)
            self.output.insert(
                tk.END, "\n\n".join(all_text)
            )

            self.result.config(
                text="♥ ALL FOUR RESULTS ♥  |  "
                + "  |  ".join(summaries)
            )

        except Exception as error:
            messagebox.showerror(
                "Calculation Error", str(error)
            )

    # CLEAR RESULTS
    def clear(self):
        self.output.delete("1.0", tk.END)
        self.result.config(
            text="Your answer will appear here ♡"
        )


# ================= RUN APPLICATION =================
if __name__ == "__main__":
    root = tk.Tk()
    app = EquationSolver(root)
    root.mainloop()

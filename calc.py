 # -------------------------------------ADVANCED CALCULATOR--------------------------------
import math
import tkinter as tk
from tkinter import ttk, messagebox

# ---------------- Core Logic Functions ----------------
def solve_problem(inputs):
    """
    Advanced Calculator
    inputs: dict => {"operation": "add/sub/mul/div/exp/linear/quadratic", "values": [...]}
    """
    processed_data = preprocess(inputs)
    result = core_logic(processed_data)
    return result

def preprocess(data):
    if not isinstance(data, dict) or "operation" not in data or "values" not in data:
        raise ValueError("Input dict hona chahiye with keys: 'operation' and 'values'")
    return data

def core_logic(data):
    op = data["operation"].lower()
    values = data["values"]

    if op == "add":
        return sum(values)

    elif op == "sub":
        result = values[0]
        for v in values[1:]:
            result -= v
        return result

    elif op == "mul":
        result = 1
        for v in values:
            result *= v
        return result

    elif op == "div":
        result = values[0]
        for v in values[1:]:
            if v == 0:
                return "Error: Division by zero!"
            result /= v
        return result

    elif op == "exp":
        if len(values) != 2:
            return "Exponent ke liye 2 values chahiye: base, power"
        return values[0] ** values[1]

    elif op == "linear":  # ax + b = 0
        if len(values) != 2:
            return "Linear eqn ke liye [a, b] chahiye"
        a, b = values
        if a == 0:
            return "No solution (a=0)"
        return -b / a

    elif op == "quadratic":  # ax^2 + bx + c = 0
        if len(values) != 3:
            return "Quadratic eqn ke liye [a, b, c] chahiye"
        a, b, c = values
        d = b**2 - 4*a*c
        if d < 0:
            return "No Real Roots"
        elif d == 0:
            return -b / (2*a)
        else:
            root1 = (-b + math.sqrt(d)) / (2*a)
            root2 = (-b - math.sqrt(d)) / (2*a)
            return root1, root2

    else:
        return "Unknown operation!"


# ---------------- GUI Code ----------------
class AdvancedCalculator:
    def __init__(self, root):
        self.root = root
        self.root.title("⚡ Advanced Calculator")
        self.root.geometry("600x400")
        self.root.configure(bg="#1e1e2f")

        # Heading
        title = tk.Label(
            root,
            text="⚡ Advanced Calculator ⚡",
            font=("Arial", 20, "bold"),
            bg="#1e1e2f",
            fg="white"
        )
        title.pack(pady=15)

        # Operation Selection
        frame = tk.Frame(root, bg="#1e1e2f")
        frame.pack(pady=10)

        tk.Label(frame, text="Select Operation:", font=("Arial", 12, "bold"), bg="#1e1e2f", fg="white").grid(row=0, column=0, padx=5)
        self.operation = ttk.Combobox(frame, values=["add", "sub", "mul", "div", "exp", "linear", "quadratic"], font=("Arial", 12))
        self.operation.grid(row=0, column=1, padx=5)
        self.operation.current(0)

        # Input field
        tk.Label(frame, text="Enter Values (comma separated):", font=("Arial", 12, "bold"), bg="#1e1e2f", fg="white").grid(row=1, column=0, padx=5, pady=10)
        self.values_entry = tk.Entry(frame, width=30, font=("Arial", 12))
        self.values_entry.grid(row=1, column=1, padx=5, pady=10)

        # Buttons
        btn_frame = tk.Frame(root, bg="#1e1e2f")
        btn_frame.pack(pady=15)

        calc_btn = tk.Button(btn_frame, text="Calculate", font=("Arial", 12, "bold"), bg="#4CAF50", fg="white", command=self.calculate)
        calc_btn.grid(row=0, column=0, padx=10)

        clear_btn = tk.Button(btn_frame, text="Clear", font=("Arial", 12, "bold"), bg="#F44336", fg="white", command=self.clear)
        clear_btn.grid(row=0, column=1, padx=10)

        exit_btn = tk.Button(btn_frame, text="Exit", font=("Arial", 12, "bold"), bg="#555", fg="white", command=root.quit)
        exit_btn.grid(row=0, column=2, padx=10)

        # Output
        self.result_label = tk.Label(
            root,
            text="Result will be shown here",
            font=("Arial", 14, "bold"),
            bg="#1e1e2f",
            fg="#FFD700"
        )
        self.result_label.pack(pady=20)

    def calculate(self):
        try:
            op = self.operation.get()
            raw_values = self.values_entry.get()
            values = list(map(float, raw_values.split(",")))
            result = solve_problem({"operation": op, "values": values})
            self.result_label.config(text=f"Result: {result}")
        except Exception as e:
            messagebox.showerror("Error", f"Invalid Input: {e}")

    def clear(self):
        self.values_entry.delete(0, tk.END)
        self.result_label.config(text="Result will be shown here")


# ---------------- Run App ----------------
if __name__ == "__main__":
    root = tk.Tk()
    app = AdvancedCalculator(root)
    root.mainloop()

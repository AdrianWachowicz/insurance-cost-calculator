# gui.py
import tkinter as tk
from tkinter import ttk, messagebox

from insurance import estimate_insurance_cost


class InsuranceApp(tk.Tk):
    def __init__(self) -> None:
        super().__init__()
        self.title("Insurance Cost Calculator")
        self.geometry("420x360")
        self.resizable(False, False)

        self.age_var = tk.StringVar()
        self.bmi_var = tk.StringVar()
        self.children_var = tk.StringVar(value="0")
        self.sex_var = tk.IntVar(value=0)       # 0=female, 1=male
        self.smoker_var = tk.IntVar(value=0)    # 0=no, 1=yes
        self.result_var = tk.StringVar(value="Result will appear here…")

        pad = {"padx": 8, "pady": 6}
        frm = ttk.Frame(self)
        frm.pack(fill="both", expand=True, padx=12, pady=12)

        ttk.Label(frm, text="Age:").grid(row=0, column=0, sticky="e", **pad)
        ttk.Entry(frm, textvariable=self.age_var, width=12).grid(row=0, column=1, sticky="w", **pad)

        ttk.Label(frm, text="BMI:").grid(row=1, column=0, sticky="e", **pad)
        ttk.Entry(frm, textvariable=self.bmi_var, width=12).grid(row=1, column=1, sticky="w", **pad)

        ttk.Label(frm, text="Children:").grid(row=2, column=0, sticky="e", **pad)
        ttk.Entry(frm, textvariable=self.children_var, width=12).grid(row=2, column=1, sticky="w", **pad)

        ttk.Label(frm, text="Sex:").grid(row=3, column=0, sticky="e", **pad)
        sex_box = ttk.Frame(frm)
        sex_box.grid(row=3, column=1, sticky="w", **pad)
        ttk.Radiobutton(sex_box, text="Female", variable=self.sex_var, value=0).pack(side="left")
        ttk.Radiobutton(sex_box, text="Male", variable=self.sex_var, value=1).pack(side="left")

        ttk.Checkbutton(frm, text="Smoker", variable=self.smoker_var, onvalue=1, offvalue=0)\
            .grid(row=4, column=1, sticky="w", **pad)

        btns = ttk.Frame(frm)
        btns.grid(row=5, column=0, columnspan=2, pady=(10, 6))
        ttk.Button(btns, text="Calculate", command=self.calculate).pack(side="left", padx=6)
        ttk.Button(btns, text="Clear", command=self.clear_fields).pack(side="left", padx=6)

        ttk.Separator(frm).grid(row=6, column=0, columnspan=2, sticky="ew", pady=(8, 6))
        ttk.Label(frm, textvariable=self.result_var, font=("SF Pro Text", 12, "bold"))\
            .grid(row=7, column=0, columnspan=2, sticky="w", **pad)

        ttk.Label(
            frm,
            text="Formula: 250*age - 128*sex + 370*bmi + 425*children + 24000*smoker - 12500",
            foreground="#6b7280",
            wraplength=380,
            justify="left",
        ).grid(row=8, column=0, columnspan=2, sticky="w", padx=4, pady=(8, 0))

    def calculate(self) -> None:
        try:
            age = int(self.age_var.get())
            bmi = float(self.bmi_var.get())
            children = int(self.children_var.get())
            sex = int(self.sex_var.get())
            smoker = int(self.smoker_var.get())

            cost = estimate_insurance_cost(
                age=age, sex=sex, bmi=bmi, children=children, smoker=smoker
            )
            self.result_var.set(f"Estimated cost: ${cost:,.2f}")

        except Exception:
            messagebox.showerror(
                "Invalid input",
                "Please verify: Age (int > 0), BMI (float > 0), Children (int >= 0).",
            )

    def clear_fields(self) -> None:
        self.age_var.set("")
        self.bmi_var.set("")
        self.children_var.set("0")
        self.sex_var.set(0)
        self.smoker_var.set(0)
        self.result_var.set("Result will appear here…")


if __name__ == "__main__":
    app = InsuranceApp()
    app.mainloop()
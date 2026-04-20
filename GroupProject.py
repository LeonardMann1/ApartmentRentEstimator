# ============================================================
# Program Name: BusAppDevelopmentProject.py
# Programmer: Leonard Mann
# Date: April 11, 2026
# Description: Apartment Rent Estimator - allows users to
#              select a floor plan and add-on options, then
#              calculates monthly rent, tax, security
#              deposit, and total move-in cost.
# ============================================================

import tkinter as tk

# ============================================================
# CONSTANTS
# ============================================================
TAX_RATE = 0.07

FLOOR_PLANS = {
    "1 Bed / 1 Bath": 950.00,
    "2 Bed / 2 Bath": 1350.00,
    "3 Bed / 3 Bath": 1850.00,
}

ADD_ONS = {
    "Pet Fee":           75.00,
    "Renters' Insurance": 20.00,
    "Furnished Unit":   200.00,
    "Parking":           50.00,
}

# Colors
BG      = "#0f1923"
CARD_BG = "#1a2d3d"
GOLD    = "#c9a84c"
WHITE   = "#f0e6d0"
GRAY    = "#607080"
LIGHT   = "#a0b0c0"


# ============================================================
# MAIN APPLICATION CLASS
# ============================================================
class ApartmentEstimator:
    def __init__(self, root):
        self.root = root
        self.root.title("Apartment Rent Estimator")
        self.root.configure(bg=BG)
        self.root.resizable(False, False)

        # State variables
        self.selected_plan = tk.StringVar(value="")
        self.addon_vars    = {name: tk.BooleanVar(value=False) for name in ADD_ONS}
        self.plan_cards    = {}
        self.addon_cards   = {}

        self.build_ui()

    # ----------------------------------------------------------
    # BUILD UI
    # ----------------------------------------------------------
    def build_ui(self):
        # ---- Header ----
        header_frame = tk.Frame(self.root, bg=BG, pady=20)
        header_frame.pack(fill="x")

        tk.Label(header_frame, text="LUXURY  LIVING",
                 bg=BG, fg=GOLD,
                 font=("Courier", 10, "bold")).pack()

        tk.Label(header_frame, text="Apartment Rent Estimator",
                 bg=BG, fg=WHITE,
                 font=("Georgia", 22)).pack(pady=(4, 0))

        # Gold divider line
        tk.Frame(self.root, bg=GOLD, height=2, width=60).pack(pady=(0, 20))

        # ---- Main container ----
        container = tk.Frame(self.root, bg=BG, padx=30)
        container.pack(fill="both")

        # ---- Section 1: Floor Plans ----
        self.build_section_label(container, "01", "Select Your Floor Plan")

        plan_frame = tk.Frame(container, bg=BG)
        plan_frame.pack(fill="x", pady=(0, 20))

        for i, (plan, price) in enumerate(FLOOR_PLANS.items()):
            self.build_plan_card(plan_frame, plan, price, i)

        # ---- Section 2: Add-ons ----
        self.build_section_label(container, "02", "Customize Your Experience",
                                 sub="Optional — select any that apply")

        addon_frame = tk.Frame(container, bg=BG)
        addon_frame.pack(fill="x", pady=(0, 20))

        for i, (name, cost) in enumerate(ADD_ONS.items()):
            self.build_addon_card(addon_frame, name, cost, i)

        # ---- Calculate Button ----
        tk.Button(container,
                  text="CALCULATE MY RENT",
                  bg=GOLD, fg=BG,
                  font=("Courier", 11, "bold"),
                  relief="flat",
                  padx=30, pady=10,
                  cursor="hand2",
                  command=self.calculate).pack(pady=20)

        # ---- Summary Frame (hidden until Calculate is clicked) ----
        self.summary_frame = tk.Frame(container, bg=CARD_BG,
                                      highlightbackground=GOLD,
                                      highlightthickness=1)

        # Bottom padding
        tk.Frame(self.root, bg=BG, height=20).pack()

    # ----------------------------------------------------------
    # SECTION LABEL
    # ----------------------------------------------------------
    def build_section_label(self, parent, number, title, sub=None):
        row = tk.Frame(parent, bg=BG)
        row.pack(fill="x", pady=(10, 8))

        tk.Label(row, text=number,
                 bg=GOLD, fg=BG,
                 font=("Courier", 9, "bold"),
                 width=3, height=1,
                 relief="flat").pack(side="left", padx=(0, 10))

        text_col = tk.Frame(row, bg=BG)
        text_col.pack(side="left")

        tk.Label(text_col, text=title,
                 bg=BG, fg=WHITE,
                 font=("Georgia", 13)).pack(anchor="w")

        if sub:
            tk.Label(text_col, text=sub,
                     bg=BG, fg=GRAY,
                     font=("Courier", 9)).pack(anchor="w")

    # ----------------------------------------------------------
    # FLOOR PLAN CARDS
    # ----------------------------------------------------------
    def build_plan_card(self, parent, plan, price, col):
        card = tk.Frame(parent, bg=CARD_BG,
                        highlightbackground=GRAY,
                        highlightthickness=1,
                        padx=16, pady=14, cursor="hand2")
        card.grid(row=0, column=col, padx=6, sticky="nsew")
        parent.columnconfigure(col, weight=1)

        tk.Label(card, text=plan,
                 bg=CARD_BG, fg=WHITE,
                 font=("Georgia", 11)).pack()

        tk.Label(card, text=f"${price:,.2f}/mo",
                 bg=CARD_BG, fg=GOLD,
                 font=("Georgia", 14, "bold")).pack(pady=(4, 0))

        def select(p=plan):
            self.selected_plan.set(p)
            self.highlight_plans()

        card.bind("<Button-1>", lambda e, p=plan: select(p))
        for child in card.winfo_children():
            child.bind("<Button-1>", lambda e, p=plan: select(p))

        self.plan_cards[plan] = card

    def highlight_plans(self):
        selected = self.selected_plan.get()
        for plan, card in self.plan_cards.items():
            if plan == selected:
                card.config(bg=CARD_BG,
                            highlightbackground=GOLD,
                            highlightthickness=2)
                for child in card.winfo_children():
                    child.config(bg=CARD_BG)
            else:
                card.config(highlightbackground=GRAY,
                            highlightthickness=1)

    # ----------------------------------------------------------
    # ADD-ON CARDS
    # ----------------------------------------------------------
    def build_addon_card(self, parent, name, cost, col):
        var  = self.addon_vars[name]
        card = tk.Frame(parent, bg=CARD_BG,
                        highlightbackground=GRAY,
                        highlightthickness=1,
                        padx=14, pady=12, cursor="hand2")
        card.grid(row=0, column=col, padx=6, sticky="nsew")
        parent.columnconfigure(col, weight=1)

        tk.Label(card, text=name,
                 bg=CARD_BG, fg=WHITE,
                 font=("Georgia", 10),
                 wraplength=100).pack()

        tk.Label(card, text=f"+${cost:.2f}/mo",
                 bg=CARD_BG, fg=GRAY,
                 font=("Courier", 9)).pack(pady=(4, 0))

        def toggle(c=card, n=name):
            var.set(not var.get())
            self.highlight_addon(n, c)

        card.bind("<Button-1>", lambda e, c=card, n=name: toggle(c, n))
        for child in card.winfo_children():
            child.bind("<Button-1>", lambda e, c=card, n=name: toggle(c, n))

        self.addon_cards[name] = card

    def highlight_addon(self, name, card):
        if self.addon_vars[name].get():
            card.config(highlightbackground=GOLD, highlightthickness=2)
            for child in card.winfo_children():
                child.config(fg=GOLD if "/mo" in child.cget("text") else WHITE)
        else:
            card.config(highlightbackground=GRAY, highlightthickness=1)
            for child in card.winfo_children():
                child.config(fg=WHITE if "/" not in child.cget("text") else GRAY)

    # ----------------------------------------------------------
    # CALCULATE
    # ----------------------------------------------------------
    def calculate(self):
        plan = self.selected_plan.get()
        if not plan:
            self.show_summary_error("Please select a floor plan first.")
            return

        base_rent   = FLOOR_PLANS[plan]
        addon_total = sum(cost for name, cost in ADD_ONS.items()
                          if self.addon_vars[name].get())
        monthly_rent = base_rent + addon_total
        tax          = monthly_rent * TAX_RATE
        security     = monthly_rent
        move_in      = monthly_rent + tax + security

        self.show_summary(plan, base_rent, addon_total,
                          monthly_rent, tax, security, move_in)

    # ----------------------------------------------------------
    # SUMMARY DISPLAY
    # ----------------------------------------------------------
    def show_summary(self, plan, base_rent, addon_total,
                     monthly_rent, tax, security, move_in):
        # Clear old summary content
        for widget in self.summary_frame.winfo_children():
            widget.destroy()
        self.summary_frame.pack(fill="x", pady=(0, 10), padx=0)

        tk.Label(self.summary_frame, text="COST SUMMARY",
                 bg=CARD_BG, fg=GOLD,
                 font=("Courier", 9, "bold"),
                 pady=14).pack()

        tk.Frame(self.summary_frame, bg=GRAY, height=1).pack(fill="x")

        # Base rent row
        self.summary_row(f"{plan} (Base Rent)", f"${base_rent:,.2f}")

        # Active add-on rows
        for name, cost in ADD_ONS.items():
            if self.addon_vars[name].get():
                self.summary_row(name, f"+${cost:,.2f}")

        tk.Frame(self.summary_frame, bg=GRAY, height=1).pack(fill="x", pady=6)

        self.summary_row("Monthly Rent",            f"${monthly_rent:,.2f}", highlight=True)
        self.summary_row("Estimated Tax (7% NC)",   f"${tax:,.2f}")
        self.summary_row("Security Deposit (1 mo.)", f"${security:,.2f}")

        tk.Frame(self.summary_frame, bg=GOLD, height=1).pack(fill="x", pady=6)

        self.summary_row("TOTAL MOVE-IN COST", f"${move_in:,.2f}", big=True)

        # Breakdown note
        note = (f"  First Month ${monthly_rent:,.2f}  +  "
                f"Tax ${tax:,.2f}  +  "
                f"Deposit ${security:,.2f}  =  ${move_in:,.2f}")
        tk.Label(self.summary_frame, text=note,
                 bg="#162533", fg=LIGHT,
                 font=("Courier", 8),
                 pady=10, wraplength=560, justify="left").pack(fill="x")

    def summary_row(self, label, value, highlight=False, big=False):
        row = tk.Frame(self.summary_frame, bg=CARD_BG)
        row.pack(fill="x", padx=20, pady=2)

        lbl_color = GOLD  if big       else (WHITE if highlight else LIGHT)
        val_color = WHITE if (big or highlight) else LIGHT
        lbl_font  = ("Georgia", 13, "bold") if big else ("Georgia", 11)
        val_font  = ("Georgia", 13, "bold") if big else ("Georgia", 11)

        tk.Label(row, text=label,
                 bg=CARD_BG, fg=lbl_color,
                 font=lbl_font, anchor="w").pack(side="left")

        tk.Label(row, text=value,
                 bg=CARD_BG, fg=val_color,
                 font=val_font, anchor="e").pack(side="right")

    def show_summary_error(self, msg):
        for widget in self.summary_frame.winfo_children():
            widget.destroy()
        self.summary_frame.pack(fill="x", pady=(0, 10))
        tk.Label(self.summary_frame, text=msg,
                 bg=CARD_BG, fg="tomato",
                 font=("Courier", 10), pady=16).pack()


# ============================================================
# RUN
# ============================================================
if __name__ == "__main__":
    root = tk.Tk()
    app  = ApartmentEstimator(root)
    root.mainloop()

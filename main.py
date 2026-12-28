import tkinter as tk
from tkinter import ttk, messagebox
from solver import calculate
from visualizer import visualize

SHAPE_INPUTS = {
    "Cube": (("Side (a)", "4"),),
    "Sphere": (("Radius (r)", "3"),),
    "Hemisphere": (("Radius (r)", "3"),),
    "Cylinder": (("Radius (r)", "2.5"), ("Height (h)", "5")),
    "Cone": (("Radius (r)", "3"), ("Height (h)", "5")),
    "Square Pyramid": (("Base Side (a)", "4"), ("Height (h)", "5")),
    "Rectangular Prism": (("Length (l)", "5"), ("Height (h)", "3"), ("Width / Breadth (w)", "4")),
}

BG = "#0b1120"
SURFACE = "#111c33"
CARD = "#1e293b"
BORDER = "#334155"
TEXT = "#f1f5f9"
MUTED = "#94a3b8"
ACCENT = "#3b82f6"
ACCENT_HOVER = "#2563eb"
SUCCESS = "#38bdf8"

selected_shape = None
shape_buttons = {}
input_rows = []


def select_shape(shape):
    """Highlight selected shape and tailor input labels/state."""
    global selected_shape
    selected_shape = shape

    for name, btn in shape_buttons.items():
        if name == shape:
            btn.configure(bg=ACCENT, fg="#ffffff", activebackground=ACCENT_HOVER, activeforeground="#ffffff")
        else:
            btn.configure(bg=CARD, fg=TEXT, activebackground=BORDER, activeforeground=TEXT)

    fields = SHAPE_INPUTS[shape]
    for idx, (lbl, entry) in enumerate(input_rows):
        if idx < len(fields):
            field_name, default_val = fields[idx]
            lbl.configure(text=field_name, fg=TEXT)
            entry.configure(state="normal")
            if not entry.get().strip():
                entry.insert(0, default_val)
        else:
            lbl.configure(text=f"Value {idx + 1} (Not needed)", fg=MUTED)
            entry.configure(state="normal")
            entry.delete(0, tk.END)
            entry.configure(state="disabled")

    status_var.set(f"Selected: {shape}")


def solve_current_shape():
    if not selected_shape:
        return
    try:
        fields = SHAPE_INPUTS[selected_shape]
        args = []
        for idx, (label, _) in enumerate(fields):
            raw = input_rows[idx][1].get().strip()
            if not raw:
                raise ValueError(f"Please enter a value for {label}.")
            args.append(float(raw))

        result = calculate(selected_shape, *args)
        if not result:
            raise ValueError(f"Unsupported shape: {selected_shape}")

        res_title_var.set(selected_shape)
        res_formula_var.set(result["formula"])
        res_volume_var.set(f"{result['volume']:.4f}".rstrip("0").rstrip("."))
        res_surface_var.set(f"{result['surface']:.4f}".rstrip("0").rstrip("."))
        res_example_var.set(f"Example: {result['example']}")
        status_var.set(f"Visualizing {selected_shape} in VPython...")

        visualize(selected_shape, *args)
    except ValueError as e:
        msg = str(e)
        if not any(k in msg for k in ("enter a value", "positive", "Unsupported")):
            msg = "Please enter valid numeric values!"
        messagebox.showerror("Invalid Input", msg)
        status_var.set("Validation error")
    except Exception as e:
        messagebox.showerror("Error", f"An error occurred: {e}")
        status_var.set("Error launching visualizer")


def reset_fields():
    for idx, (_, entry) in enumerate(input_rows):
        entry.configure(state="normal")
        entry.delete(0, tk.END)
        if selected_shape and idx >= len(SHAPE_INPUTS[selected_shape]):
            entry.configure(state="disabled")
    status_var.set("Inputs cleared")


# Main Window
root = tk.Tk()
root.title("3D Shapes Explorer Studio")
root.geometry("980x620")
root.minsize(860, 560)
root.configure(bg=BG)

style = ttk.Style()
style.theme_use("clam")
style.configure("Dark.TEntry", fieldbackground=BG, foreground=TEXT, bordercolor=BORDER, insertcolor=TEXT, padding=6)

# Header
header = tk.Frame(root, bg=SURFACE, bd=0, highlightthickness=1, highlightbackground=BORDER)
header.pack(fill="x", padx=16, pady=(14, 8))

tk.Label(header, text="3D Shapes Explorer Studio", font=("Segoe UI", 16, "bold"), bg=SURFACE, fg=TEXT).pack(
    side="left", padx=16, pady=12
)
status_var = tk.StringVar(value="Ready")
tk.Label(header, textvariable=status_var, font=("Segoe UI", 9, "bold"), bg=CARD, fg=SUCCESS, padx=10, pady=4).pack(
    side="right", padx=16, pady=12
)

# Body
body = tk.Frame(root, bg=BG)
body.pack(fill="both", expand=True, padx=16, pady=(0, 16))
body.grid_rowconfigure(0, weight=1)
body.grid_columnconfigure(1, weight=1)

# ================= LEFT PANEL =================
left_frame = tk.Frame(body, bg=SURFACE, highlightthickness=1, highlightbackground=BORDER, width=360)
left_frame.grid(row=0, column=0, sticky="nswe", padx=(0, 12))
left_frame.grid_propagate(False)

tk.Label(left_frame, text="CHOOSE SHAPE", font=("Segoe UI", 9, "bold"), bg=SURFACE, fg=MUTED).pack(
    anchor="w", padx=16, pady=(16, 8)
)

grid_frame = tk.Frame(left_frame, bg=SURFACE)
grid_frame.pack(fill="x", padx=16)
grid_frame.grid_columnconfigure(0, weight=1)
grid_frame.grid_columnconfigure(1, weight=1)

for idx, name in enumerate(SHAPE_INPUTS):
    row, col = divmod(idx, 2)
    span = 2 if idx == len(SHAPE_INPUTS) - 1 and col == 0 else 1
    btn = tk.Button(
        grid_frame,
        text=name,
        font=("Segoe UI", 9, "bold"),
        bg=CARD,
        fg=TEXT,
        relief="flat",
        cursor="hand2",
        pady=7,
        command=lambda s=name: select_shape(s),
    )
    btn.grid(row=row, column=col, columnspan=span, sticky="we", padx=3, pady=3)
    shape_buttons[name] = btn

tk.Label(left_frame, text="DIMENSIONS", font=("Segoe UI", 9, "bold"), bg=SURFACE, fg=MUTED).pack(
    anchor="w", padx=16, pady=(16, 6)
)

inputs_frame = tk.Frame(left_frame, bg=SURFACE)
inputs_frame.pack(fill="x", padx=16)

for idx in range(3):
    lbl = tk.Label(inputs_frame, text=f"Value {idx + 1}", font=("Segoe UI", 9, "bold"), bg=SURFACE, fg=TEXT, anchor="w")
    lbl.pack(fill="x", pady=(6, 2))
    ent = ttk.Entry(inputs_frame, style="Dark.TEntry", font=("Segoe UI", 10))
    ent.pack(fill="x")
    ent.bind("<Return>", lambda _e: solve_current_shape())
    input_rows.append((lbl, ent))

btn_row = tk.Frame(left_frame, bg=SURFACE)
btn_row.pack(fill="x", padx=16, pady=(18, 12))

tk.Button(
    btn_row,
    text="Calculate & Visualize",
    font=("Segoe UI", 10, "bold"),
    bg=ACCENT,
    fg="#ffffff",
    activebackground=ACCENT_HOVER,
    activeforeground="#ffffff",
    relief="flat",
    cursor="hand2",
    pady=9,
    command=solve_current_shape,
).pack(side="left", fill="x", expand=True, padx=(0, 6))

tk.Button(
    btn_row,
    text="Clear",
    font=("Segoe UI", 10, "bold"),
    bg=CARD,
    fg=TEXT,
    activebackground=BORDER,
    activeforeground=TEXT,
    relief="flat",
    cursor="hand2",
    pady=9,
    padx=14,
    command=reset_fields,
).pack(side="right")

# ================= RIGHT PANEL =================
right_frame = tk.Frame(body, bg=SURFACE, highlightthickness=1, highlightbackground=BORDER)
right_frame.grid(row=0, column=1, sticky="nswe")

tk.Label(right_frame, text="LIVE CALCULATION RESULTS", font=("Segoe UI", 9, "bold"), bg=SURFACE, fg=MUTED).pack(
    anchor="w", padx=20, pady=(18, 8)
)

res_card = tk.Frame(right_frame, bg=CARD, highlightthickness=1, highlightbackground=BORDER, padx=18, pady=16)
res_card.pack(fill="x", padx=20)

res_title_var = tk.StringVar(value="Select a shape")
res_formula_var = tk.StringVar(value="V = a³ | SA = 6a²")
res_volume_var = tk.StringVar(value="-")
res_surface_var = tk.StringVar(value="-")
res_example_var = tk.StringVar(value="Example: -")

tk.Label(res_card, textvariable=res_title_var, font=("Segoe UI", 15, "bold"), bg=CARD, fg=TEXT).pack(anchor="w")
tk.Label(
    res_card, textvariable=res_formula_var, font=("Consolas", 11), bg=BG, fg=SUCCESS, padx=10, pady=6
).pack(fill="x", pady=(8, 12))

metrics = tk.Frame(res_card, bg=CARD)
metrics.pack(fill="x")
metrics.grid_columnconfigure(0, weight=1)
metrics.grid_columnconfigure(1, weight=1)

for col, title_text, var in ((0, "VOLUME", res_volume_var), (1, "SURFACE AREA", res_surface_var)):
    box = tk.Frame(metrics, bg=BG, highlightthickness=1, highlightbackground=BORDER, padx=12, pady=10)
    box.grid(row=0, column=col, sticky="we", padx=(0, 6) if col == 0 else (6, 0))
    tk.Label(box, text=title_text, font=("Segoe UI", 8, "bold"), bg=BG, fg=MUTED).pack(anchor="w")
    tk.Label(box, textvariable=var, font=("Segoe UI", 16, "bold"), bg=BG, fg=TEXT).pack(anchor="w", pady=(2, 0))

tk.Label(res_card, textvariable=res_example_var, font=("Segoe UI", 10), bg=CARD, fg=MUTED).pack(anchor="w", pady=(12, 0))

# Controls guide
tk.Label(right_frame, text="3D VISUALIZATION CONTROLS", font=("Segoe UI", 9, "bold"), bg=SURFACE, fg=MUTED).pack(
    anchor="w", padx=20, pady=(20, 8)
)

guide = tk.Frame(right_frame, bg=CARD, highlightthickness=1, highlightbackground=BORDER, padx=18, pady=14)
guide.pack(fill="both", expand=True, padx=20, pady=(0, 20))

instructions = (
    "Click 'Calculate & Visualize' to open the interactive 3D VPython canvas.\n\n"
    "Mouse Controls (Camera):\n"
    "   • Left-drag    : Rotate camera view\n"
    "   • Scroll wheel : Zoom in / out\n"
    "   • Right-drag   : Pan camera\n\n"
    "Keyboard Controls (click 3D canvas first):\n"
    "   • A / D or Left / Right : Move along X axis\n"
    "   • R / F                 : Move along Y axis\n"
    "   • W / S or Up / Down    : Move along Z axis\n"
    "   • Shift (hold)          : Faster movement\n"
    "   • Spacebar              : Reset to center\n\n"
    "Tip: For the browser-native modern studio UI, run:\n"
    "   python web_app.py  →  http://127.0.0.1:5050"
)
tk.Label(guide, text=instructions, font=("Segoe UI", 10), bg=CARD, fg=TEXT, justify="left", anchor="nw").pack(
    fill="both", expand=True
)

select_shape("Cube")
root.mainloop()

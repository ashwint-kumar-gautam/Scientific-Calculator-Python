
import tkinter as tk
import math

# Main window
root = tk.Tk()
root.title("ASHWINT SCIENTIFIC CALCULATOR")
root.geometry("390x650")
root.resizable(False, False)
root.configure(bg="#171923")

BG = "#171923"
DISPLAY_BG = "#252A38"
PURPLE = "#7C3AED"
BLUE = "#2563EB"
GREEN = "#16A34A"
RED = "#B45353"
NUMBER = "#343A4B"
WHITE = "#FFFFFF"
HOVER = "#64748B"

# Header
header = tk.Label(
    root,
    text="ASHWINT CALCULATOR",
    font=("Arial", 16, "bold"),
    bg=BG,
    fg=WHITE
)
header.pack(pady=(15, 5))

subtitle = tk.Label(
    root,
    text="SCIENTIFIC CALCULATOR",
    font=("Arial", 9),
    bg=BG,
    fg="#9CA3AF"
)
subtitle.pack(pady=(0, 12))

# Display area
display_frame = tk.Frame(
    root,
    bg=DISPLAY_BG,
    padx=12,
    pady=10
)
display_frame.pack(fill="x", padx=15, pady=5)

display = tk.Entry(
    display_frame,
    font=("Arial", 20),
    justify="right",
    bg=DISPLAY_BG,
    fg=WHITE,
    insertbackground=WHITE,
    relief="flat",
    bd=0
)
display.pack(fill="x", ipady=5)

result_label = tk.Label(
    display_frame,
    text="",
    font=("Arial", 15),
    anchor="e",
    bg=DISPLAY_BG,
    fg="#4ADE80"
)
result_label.pack(fill="x", pady=(5, 0))

# Insert values
def click(value):

    special = {
        "sin": "sin(",
        "cos": "cos(",
        "log": "log(",
        "√": "sqrt(",
        "x²": "**2",
        "π": "pi",
        "×": "*",
        "÷": "/"
    }

    display.insert(tk.END, special.get(value, value))
    result_label.config(text="")

# Clear everything
def clear():
    display.delete(0, tk.END)
    result_label.config(text="")

# Backspace
def backspace():
    current = display.get()

    if current:
        display.delete(len(current) - 1, tk.END)

    result_label.config(text="")

# Scientific functions
def sine(x):
    return math.sin(math.radians(x))

def cosine(x):
    return math.cos(math.radians(x))

def logarithm(x):
    return math.log10(x)

def square_root(x):
    return math.sqrt(x)

# Calculate
def calculate():

    try:
        expression = display.get()

        allowed = {
            "sin": sine,
            "cos": cosine,
            "log": logarithm,
            "sqrt": square_root,
            "pi": math.pi
        }

        result = eval(
            expression,
            {"__builtins__": {}},
            allowed
        )

        result_label.config(text="= " + str(result))

    except Exception:
        result_label.config(text="Invalid expression")


# ==================================
# CUSTOM ROUNDED BUTTON CLASS
# ==================================

class RoundedButton(tk.Canvas):

    def __init__(
        self,
        parent,
        text,
        command,
        bg_color,
        width=75,
        height=55,
        radius=15
    ):

        super().__init__(
            parent,
            width=width,
            height=height,
            bg=BG,
            highlightthickness=0,
            cursor="hand2"
        )

        self.command = command
        self.bg_color = bg_color
        self.text = text
        self.radius = radius

        self.draw_button()

        # Mouse events
        self.bind("<Button-1>", self.on_click)
        self.bind("<Enter>", self.on_hover)
        self.bind("<Leave>", self.on_leave)

    # Draw rounded rectangle
    def draw_button(self, color=None):

        self.delete("all")

        if color is None:
            color = self.bg_color

        width = int(self["width"])
        height = int(self["height"])
        r = self.radius

        self.create_polygon(
            r, 0,
            width-r, 0,
            width, r,
            width, height-r,
            width-r, height,
            r, height,
            0, height-r,
            0, r,
            smooth=True,
            fill=color,
            outline=color
        )

        # Button text
        self.create_text(
            width / 2,
            height / 2,
            text=self.text,
            fill=WHITE,
            font=("Arial", 13, "bold")
        )

    # Button click
    def on_click(self, event):

        self.command()

    # Hover effect
    def on_hover(self, event):

        self.draw_button(HOVER)

    # Restore original colour
    def on_leave(self, event):

        self.draw_button()


# Button layout
buttons = [
    ["sin", "cos", "log", "√"],
    ["x²", "π", "(", ")"],
    ["7", "8", "9", "÷"],
    ["4", "5", "6", "×"],
    ["1", "2", "3", "-"],
    ["0", ".", "C", "+"],
    ["BACK", "CLEAR", "=", ""]
]

# Button colour selection
def get_color(value):

    if value in ["sin", "cos", "log", "√", "x²", "π"]:
        return PURPLE

    elif value in ["+", "-", "×", "÷", "(", ")"]:
        return BLUE

    elif value == "=":
        return GREEN

    elif value in ["CLEAR", "C", "BACK"]:
        return RED

    return NUMBER


# Button commands
def get_command(value):

    if value == "=":
        return calculate

    elif value in ["CLEAR", "C"]:
        return clear

    elif value == "BACK":
        return backspace

    return lambda: click(value)


# Create rounded buttons
for row in buttons:

    frame = tk.Frame(root, bg=BG)
    frame.pack(expand=True, fill="both", padx=10)

    for value in row:

        if value == "":
            continue

        color = get_color(value)

        button = RoundedButton(
            frame,
            text=value,
            command=get_command(value),
            bg_color=color,
            width=75,
            height=55,
            radius=15
        )

        button.pack(
            side="left",
            expand=True,
            fill="both",
            padx=3,
            pady=3
        )


# Keyboard support
root.bind("<Return>", lambda event: calculate())
root.bind("<Escape>", lambda event: clear())

root.mainloop()

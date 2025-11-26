import os, json, math
from sympy import symbols, diff, integrate, sin, cos, tan, cot, sec, csc, Rational, sympify
from Control import *

'''
Model
'''
class CornellNotesFrame(tk.Frame):
    def __init__(self, parent, notebook_name="My Notebook"):
        super().__init__(parent, bg="#fefefe")
        self.notebook_name = notebook_name  # Title shown at top
        self.build_layout()

    def build_layout(self):
        # Title label
        tk.Label(self, text=f"Cornell Notes: {self.notebook_name}", font=("Arial", 14, "bold"), bg="#fefefe").pack(pady=(0, 10))

        # Main content area container
        container = tk.Frame(self, bg="#fefefe")
        container.pack(fill="both", expand=True)

        # Cue section on the left
        self.cue_text = tk.Text(container, width=25, height=25, wrap="word", bg="#f0f8ff")
        self.cue_text.pack(side="left", fill="y", padx=(0, 10))

        # Main notes area
        self.notes_text = tk.Text(container, width=60, height=25, wrap="word", bg="#ffffff")
        self.notes_text.pack(side="left", fill="both", expand=True, padx=(0, 10))

        # Summary section at the bottom
        self.summary_text = tk.Text(self, height=5, wrap="word", bg="#f5f5dc")
        self.summary_text.pack(fill="x", pady=(10, 0))

class EisenhowerMatrixFrame(tk.Frame):
    def __init__(self, parent):
        super().__init__(parent, bg="#fefefe")
        self.build_layout()

    def build_layout(self):
        # Title label
        tk.Label(self, text="Eisenhower Matrix", font=("Arial", 14, "bold"), bg="#fefefe").pack(pady=(0, 10))

        # Main grid container
        matrix = tk.Frame(self)
        matrix.pack(expand=True, fill="both")

        # Define four priority categories with colors
        categories = [
            ("Urgent & Important", "#ff9999"),
            ("Not Urgent & Important", "#99ff99"),
            ("Urgent & Not Important", "#ffff99"),
            ("Not Urgent & Not Important", "#cccccc"),
        ]

        self.text_boxes = {}
        for i, (title, color) in enumerate(categories):
            # Create colored quadrant frames
            frame = tk.Frame(matrix, bd=2, relief="groove", bg=color)
            frame.grid(row=i // 2, column=i % 2, padx=5, pady=5, sticky="nsew")
            matrix.grid_rowconfigure(i // 2, weight=1)
            matrix.grid_columnconfigure(i % 2, weight=1)

            # Category label
            label = tk.Label(frame, text=title, bg=color, font=("Arial", 10, "bold"))
            label.pack()

            # Text area for tasks
            text_box = tk.Text(frame, height=10, wrap="word", bg=color)
            text_box.pack(expand=True, fill="both")

            self.text_boxes[title] = text_box

    def get_matrix_content(self):
        # Return dictionary of quadrant content
        return {k: box.get("1.0", "end-1c") for k, box in self.text_boxes.items()}

class SWOTAnalysisFrame(tk.Frame):
    def __init__(self, parent, notebook_name="My Notebook"):
        super().__init__(parent, bg="#fefefe")
        self.notebook_name = notebook_name
        self.build_layout()

    def build_layout(self):
        # Title label
        tk.Label(self, text="Eisenhower Matrix", font=("Arial", 14, "bold"), bg="#fefefe").pack(pady=(0, 10))

        # Grid container
        matrix = tk.Frame(self)
        matrix.pack(expand=True, fill="both")

        # SWOT categories with background colors
        categories = [
            ("Strength", "#ff9999"),
            ("Weakness", "#99ff99"),
            ("Opportunities", "#ffff99"),
            ("Threat", "#cccccc"),
        ]

        self.text_boxes = {}
        for i, (title, color) in enumerate(categories):
            # Each category frame
            frame = tk.Frame(matrix, bd=2, relief="groove", bg=color)
            frame.grid(row=i // 2, column=i % 2, padx=5, pady=5, sticky="nsew")
            matrix.grid_rowconfigure(i // 2, weight=1)
            matrix.grid_columnconfigure(i % 2, weight=1)

            label = tk.Label(frame, text=title, bg=color, font=("Arial", 10, "bold"))
            label.pack()

            # Text area for SWOT input
            text_box = tk.Text(frame, height=10, wrap="word", bg=color)
            text_box.pack(expand=True, fill="both")

            self.text_boxes[title] = text_box

    def get_matrix_content(self):
        # Return SWOT data from text fields
        return {k: box.get("1.0", "end-1c") for k, box in self.text_boxes.items()}

class KWLChartFrame(tk.Frame):
    def __init__(self, parent):
        super().__init__(parent, bg="#fefefe")
        self.build_layout()

    def build_layout(self):
        # Title label
        tk.Label(self, text="KWL Chart", font=("Arial", 14, "bold"), bg="#fefefe").pack(pady=(0, 10))

        # KWL chart sections with colors
        categories = [
            ("Know", "#dcedc8"),
            ("Want to Know", "#ffe082"),
            ("Learned", "#b3e5fc"),
        ]

        self.text_boxes = {}
        for label_text, color in categories:
            frame = tk.Frame(self, bg=color, bd=2, relief="groove", padx=5, pady=5)
            frame.pack(fill="both", expand=True, pady=5, padx=5)

            label = tk.Label(frame, text=label_text, bg=color, font=("Arial", 10, "bold"))
            label.pack(anchor="w")

            # Text field for each section
            text_box = tk.Text(frame, height=6, wrap="word")
            text_box.pack(fill="both", expand=True)
            self.text_boxes[label_text] = text_box

    def get_kwl_content(self):
        # Return KWL chart contents
        return {k: box.get("1.0", "end-1c") for k, box in self.text_boxes.items()}

class DecisionMatrixFrame(tk.Frame):
    def __init__(self, parent):
        super().__init__(parent, bg="#fefefe")
        self.build_layout()

    def build_layout(self):
        # Title label
        tk.Label(self, text="Decision Matrix", font=("Arial", 14, "bold"), bg="#fefefe").pack(pady=(0, 10))

        # Table headers
        headers = ["Option", "Criteria 1", "Criteria 2", "Criteria 3"]
        self.entries = []

        header_frame = tk.Frame(self, bg="#e0e0e0")
        header_frame.pack(fill="x")
        for h in headers:
            tk.Label(header_frame, text=h, width=15, bg="#e0e0e0", font=("Arial", 10, "bold")).pack(side="left", padx=1)

        # Input rows (4 options)
        for _ in range(4):
            row_frame = tk.Frame(self)
            row_frame.pack(fill="x", pady=1)

            row_entries = []
            for _ in headers:
                e = tk.Entry(row_frame, width=18)
                e.pack(side="left", padx=1)
                row_entries.append(e)
            self.entries.append(row_entries)

    def get_matrix_data(self):
        # Returns list of rows with input values
        return [[entry.get() for entry in row] for row in self.entries]

class KanbanBoardFrame(tk.Frame):
    def __init__(self, parent):
        super().__init__(parent, bg="#fefefe")
        self.build_layout()

    def build_layout(self):
        # Title label
        tk.Label(self, text="Project Kanban Board", font=("Arial", 14, "bold"), bg="#fefefe").pack(pady=(0, 10))

        board = tk.Frame(self)
        board.pack(fill="both", expand=True)

        # Kanban categories
        categories = [
            ("To Do", "#f8bbd0"),
            ("In Progress", "#ffe082"),
            ("Done", "#c8e6c9"),
        ]

        self.text_boxes = {}
        for title, color in categories:
            # Column for each category
            frame = tk.Frame(board, bg=color, bd=2, relief="groove", padx=5, pady=5)
            frame.pack(side="left", fill="both", expand=True, padx=5)

            label = tk.Label(frame, text=title, bg=color, font=("Arial", 10, "bold"))
            label.pack()

            # Task list area
            text_box = tk.Text(frame, wrap="word")
            text_box.pack(fill="both", expand=True)
            self.text_boxes[title] = text_box

    def get_kanban_content(self):
        # Returns task contents from each column
        return {k: box.get("1.0", "end-1c") for k, box in self.text_boxes.items()}

x = symbols('x')

class SciCalculator(tk.Frame):
    def __init__(self, master=None):
        super().__init__(master)
        self.display = tk.Entry(self, font=("Consolas", 18), justify="right", bd=3, relief="ridge")  # Input/display field
        self.display.pack(fill="x", pady=(0, 10))
        self.shift = False  # Toggle for Shift mode
        self.alpha = False  # Toggle for Alpha mode
        self.create_buttons()  # Generate calculator buttons

    def create_buttons(self):
        # Button styling config
        btn_cfg = {
            "font": ("Segoe UI Symbol", 11),
            "bg": "#f0f0f0",
            "fg": "#000000",
            "width": 6,
            "height": 3,
            "relief": "raised",
            "bd": 1,
            "activebackground": "#e0e0e0"
        }

        # Button layout by row
        button_rows = [
            ["Shift", "Alpha", "(", ")", "↔", "C"],
            ["7", "8", "9", "÷", "√", "sin"],
            ["4", "5", "6", "×", "^", "cos"],
            ["1", "2", "3", "-", "π", "tan"],
            ["0", ".", "=", "+", "x", "⁻¹"],
            ["∫", "d/dx", "cot", "sec", "csc", "ln"],
        ]

        for row in button_rows:
            row_frame = tk.Frame(self)
            row_frame.pack(expand=True, fill="both", pady=1)
            for label in row:
                tk.Button(row_frame, text=label, command=lambda val=label: self.on_button_click(val), **btn_cfg).pack(side="left", expand=True, fill="both", padx=2)

    def on_button_click(self, char):
        # Button click behavior
        if char == "C":
            self.display.delete(0, "end")
        elif char == "=":
            self.evaluate()
        elif char == "d/dx":
            self.differentiate()
        elif char == "∫":
            self.integrate_expr()
        elif char == "π":
            self.display.insert("end", str(math.pi))
        elif char == "⁻¹":
            self.display.insert("end", "**-1")
        elif char == "^":
            self.display.insert("end", "**")
        elif char == "÷":
            self.display.insert("end", "/")
        elif char == "×":
            self.display.insert("end", "*")
        elif char == "√":
            self.display.insert("end", "sqrt(")
        elif char == "ln":
            self.display.insert("end", "log(")
        elif char == "↔":  # Decimal to fraction conversion
            self.to_fraction()
        elif char == "Shift":
            self.shift = not self.shift
            print("Shift mode:", self.shift)
        elif char == "Alpha":
            self.alpha = not self.alpha
            print("Alpha mode:", self.alpha)
        else:
            self.display.insert("end", char)

    def evaluate(self):
        # Evaluate math expression from entry
        expr = self.display.get()
        try:
            result = eval(expr, {
                "sqrt": math.sqrt,
                "pow": math.pow,
                "log": math.log,
                "sin": math.sin,
                "cos": math.cos,
                "tan": math.tan,
                "cot": lambda x: 1 / math.tan(x),
                "sec": lambda x: 1 / math.cos(x),
                "csc": lambda x: 1 / math.sin(x),
                "pi": math.pi,
                "__builtins__": {}
            })
            self.display.delete(0, "end")
            self.display.insert("end", str(result))
        except Exception as e:
            self.display.delete(0, "end")
            self.display.insert("end", f"Error: {e}")
            print("[Eval Error]", e)

    def differentiate(self):
        # Symbolic differentiation
        expr = self.display.get()
        try:
            result = diff(sympify(expr), x)
            self.display.delete(0, "end")
            self.display.insert("end", str(result))
        except Exception as e:
            self.display.delete(0, "end")
            self.display.insert("end", "Diff Err")
            print("[Diff Error]", e)

    def integrate_expr(self):
        # Symbolic integration
        expr = self.display.get()
        try:
            result = integrate(sympify(expr), x)
            self.display.delete(0, "end")
            self.display.insert("end", str(result))
        except Exception as e:
            self.display.delete(0, "end")
            self.display.insert("end", "Intg Err")
            print("[Int Error]", e)

    def to_fraction(self):
        # Convert decimal input to fraction
        expr = self.display.get()
        try:
            num = float(expr)
            frac = Rational(num).limit_denominator()
            self.display.delete(0, "end")
            self.display.insert("end", str(frac))
        except ValueError:
            self.display.delete(0, "end")
            self.display.insert("end", "Frac Err: Invalid Number")
            print("[Fraction Error] Invalid input for fraction conversion.")
        except Exception as e:
            self.display.delete(0, "end")
            self.display.insert("end", f"Frac Err: {e}")
            print("[Fraction Error]", e)

class WeeklyPlannerWindow(tk.Frame):
    def __init__(self, master=None):
        super().__init__(master)
        self.bg_color = "#fff8dc"
        self.create_planner()

    def create_planner(self):
        # Create a label for the Weekly Planner section
        planner_label = tk.Label(self, text="Weekly Planner", font=("Arial", 18, "bold"), bg=self.bg_color)
        planner_label.grid(row=0, column=0, columnspan=7, pady=20)

        # Days of the week
        days = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]

        # Configure the grid layout to ensure equal column widths
        for i in range(7):
            self.grid_columnconfigure(i, weight=1, uniform="equal")

        # Create a Text widget for each day of the week
        self.text_widgets = {}
        for i, day in enumerate(days):
            day_label = tk.Label(self, text=day, font=("Arial", 12, "bold"), bg=self.bg_color)
            day_label.grid(row=1, column=i, padx=10, pady=(0, 5), sticky="nsew")

            text_widget = tk.Text(self, height=6, wrap=tk.WORD, bd=2, relief="solid", font=("Arial", 10), padx=5, pady=5)
            text_widget.grid(row=2, column=i, padx=10, pady=5, sticky="nsew")
            self.text_widgets[day] = text_widget

        # Add a clear all button below the text widgets
        clear_button = tk.Button(self, text="Clear All", command=self.clear_all, bg="#ffeb3b", fg="#000", font=("Arial", 12))
        clear_button.grid(row=3, column=0, columnspan=7, pady=15, sticky="nsew")

    def get_todos(self):
        # Retrieve all the to-do lists from the text widgets
        todos = {}
        for day, text_widget in self.text_widgets.items():
            todos[day] = text_widget.get("1.0", "end-1c").strip()
        return todos

    def clear_all(self):
        # Clear all text fields
        for text_widget in self.text_widgets.values():
            text_widget.delete("1.0", "end")

class Spreadsheet(tk.Frame):
    def __init__(self, master=None, rows=10, columns=5, on_close=None):
        super().__init__(master)
        self.on_close = on_close  # Callback to close spreadsheet view
        self.build_ui(rows, columns)  # Initialize UI

    def build_ui(self, rows, columns):
        self.grid_columnconfigure(0, weight=1)
        self.grid_rowconfigure(1, weight=1)

        # Top button bar
        button_frame = tk.Frame(self)
        button_frame.grid(row=0, column=0, sticky="ew", pady=(0, 5))

        tk.Button(button_frame, text="➕🡃 add row", command=self.add_row).pack(side="left", padx=2)
        tk.Button(button_frame, text="➕➧ add column", command=self.add_column).pack(side="left", padx=2)
        tk.Button(button_frame, text="💾 save", command=self.save_data).pack(side="left", padx=2)
        tk.Button(button_frame, text="📂 open", command=self.load_data).pack(side="left", padx=2)
        tk.Button(button_frame, text="⬅️🗒️ go back", command=self.close_spreadsheet).pack(side="left", padx=2)

        # Spreadsheet widget
        self.sheet = Sheet(self, data=[["" for _ in range(columns)] for _ in range(rows)])
        self.sheet.enable_bindings((
            "single_select", "row_select", "column_select",
            "arrowkeys", "right_click_popup_menu",
            "rc_select", "copy", "cut", "paste",
            "delete", "undo", "edit_cell"))
        self.sheet.grid(row=1, column=0, sticky="nsew")

    def close_spreadsheet(self):
        # Invoke close callback if defined
        if self.on_close:
            self.on_close()

    def add_row(self):
        # Append a new row to the current data
        current_data = self.sheet.get_sheet_data()
        current_columns = len(current_data[0]) if current_data else 0
        current_data.append(["" for _ in range(current_columns)])
        self.sheet.set_sheet_data(current_data)

    def add_column(self):
        # Append a new column to each row
        current_data = self.sheet.get_sheet_data()
        for row in current_data:
            row.append("")
        self.sheet.set_sheet_data(current_data)

    def save_data(self):
        # Save spreadsheet data to a JSON file
        data = [row[:] for row in self.sheet.data]
        file_path = filedialog.asksaveasfilename(defaultextension=".json",
                                                 filetypes=[("JSON Files", "*.json")],
                                                 initialdir=os.getcwd())
        if file_path:
            with open(file_path, "w") as f:
                json.dump(data, f, indent=4)
            messagebox.showinfo("Saved", f"Spreadsheet saved to {file_path}")

    def load_data(self):
        # Load spreadsheet data from a JSON file
        file_path = filedialog.askopenfilename(defaultextension=".json",
                                               filetypes=[("JSON Files", "*.json")],
                                               initialdir=os.getcwd())
        if not file_path:
            return

        with open(file_path, "r") as f:
            data = json.load(f)

        if isinstance(data, list) and all(isinstance(row, list) for row in data):
            self.sheet.set_sheet_data(data)
        else:
            messagebox.showerror("Load Error", "Invalid spreadsheet format")

class MusicSheet(tk.Frame):
    def __init__(self, master=None, on_close=None):
        super().__init__(master)
        self.master = master
        self.on_close = on_close
        self.stanzas = [[]]  # Holds note data per stanza
        self.note_radius = 5
        self.canvas_top_margin = 20
        self.staff_top = 30
        self.line_spacing = 20
        self.stanza_height = 160

        # Music configuration defaults
        self.current_clef = "G"
        self.note_type = "quarter"
        self.note_modifier = "natural"
        self.stem_direction = "up"
        self.octave = 4
        self.time_signature = "4/4"
        self.key_signature = "C"

        self.setup_ui()

    def setup_ui(self):
        # Create toolbar
        button_frame = tk.Frame(self)
        button_frame.grid(row=0, column=0, sticky="ew", pady=(5, 0))

        # Note input options
        tk.Label(button_frame, text="Note Type:").pack(side="left", padx=2)
        self.note_var = tk.StringVar(value="quarter")
        note_options = ["whole", "half", "quarter", "eighth", "sixteenth", "rest"]
        tk.OptionMenu(button_frame, self.note_var, *note_options, command=self.set_note_type).pack(side="left")

        tk.Label(button_frame, text="Modifier:").pack(side="left", padx=2)
        self.modifier_var = tk.StringVar(value="natural")
        modifier_options = ["natural", "sharp", "flat"]
        tk.OptionMenu(button_frame, self.modifier_var, *modifier_options, command=self.set_modifier).pack(side="left")

        tk.Label(button_frame, text="Clef:").pack(side="left", padx=2)
        self.clef_var = tk.StringVar(value="G")
        clef_options = ["G", "F"]
        tk.OptionMenu(button_frame, self.clef_var, *clef_options, command=self.set_clef).pack(side="left")

        # Action buttons
        tk.Button(button_frame, text="➕ Stanza", command=self.add_stanza).pack(side="left", padx=2)
        tk.Button(button_frame, text="🧽 Clear", command=self.clear_sheet).pack(side="left", padx=2)
        tk.Button(button_frame, text="💾 Save", command=self.save_notes).pack(side="left", padx=2)
        tk.Button(button_frame, text="📂 Load", command=self.load_notes).pack(side="left", padx=2)
        tk.Button(button_frame, text="⬅️🗒️ Close", command=self.close).pack(side="left", padx=2)

        # Canvas for drawing music
        self.canvas = tk.Canvas(self, bg="white")
        self.canvas.grid(row=1, column=0, sticky="nsew")
        self.canvas.bind("<Button-1>", self.place_note)

        self.grid_rowconfigure(1, weight=1)
        self.grid_columnconfigure(0, weight=1)

        self.draw_all_stanzas()

    def set_note_type(self, val):
        self.note_type = val

    def set_modifier(self, val):
        self.note_modifier = val

    def set_clef(self, val):
        self.current_clef = val
        self.draw_all_stanzas()

    def draw_all_stanzas(self):
        # Redraw all stanzas and notes
        self.canvas.delete("all")
        for index, stanza in enumerate(self.stanzas):
            stanza_top = self.canvas_top_margin + index * self.stanza_height
            staff_y_offset = stanza_top + self.staff_top

            # Draw 5 staff lines
            for i in range(5):
                y = staff_y_offset + i * self.line_spacing
                self.canvas.create_line(40, y, 1000, y, width=2)

            # Draw clef
            clef_symbol = "🎼" if self.current_clef == "G" else "𝄢"
            self.canvas.create_text(30, staff_y_offset + 35, text=clef_symbol, font=("Arial", 30), tags="clef")

            # Draw notes
            for note in stanza:
                self.draw_note(*note, stanza_top)

    def draw_note(self, x, y, note_type, modifier, stem_dir, octave, stanza_top):
        abs_y = y + stanza_top
        if note_type == "rest":
            self.canvas.create_rectangle(x-5, abs_y-5, x+5, abs_y+5, fill="black")
            return

        fill_color = "black" if note_type != "half" else "white"
        outline_color = "black"
        self.canvas.create_oval(x-5, abs_y-5, x+5, abs_y+5, fill=fill_color, outline=outline_color)

        # Add accidentals
        if modifier == "sharp":
            self.canvas.create_text(x-10, abs_y, text="♯", font=("Arial", 12))
        elif modifier == "flat":
            self.canvas.create_text(x-10, abs_y, text="♭", font=("Arial", 12))

        # Draw stem and flags
        if note_type in ["quarter", "eighth", "sixteenth"]:
            stem_x = x+5 if stem_dir == "up" else x-5
            stem_y1 = abs_y
            stem_y2 = abs_y-20 if stem_dir == "up" else abs_y+20
            self.canvas.create_line(stem_x, stem_y1, stem_x, stem_y2, width=2)

            if note_type == "eighth":
                flag_dir = -10 if stem_dir == "up" else 10
                self.canvas.create_line(stem_x, stem_y2, stem_x+5, stem_y2+flag_dir, width=2)
            elif note_type == "sixteenth":
                for i in range(2):
                    flag_dir = -10 + i*5 if stem_dir == "up" else 10 - i*5
                    self.canvas.create_line(stem_x, stem_y2+i*5, stem_x+5, stem_y2+flag_dir, width=2)

    def get_nearest_staff_y(self, y, staff_top):
        # Get closest line or space on staff
        all_y = [staff_top + i * self.line_spacing for i in range(5)]
        all_y += [(all_y[i] + all_y[i + 1]) // 2 for i in range(4)]
        return min(all_y, key=lambda line_y: abs(line_y - y))

    def place_note(self, event):
        # Handle click to place note
        y_relative = event.y - self.canvas_top_margin
        stanza_index = y_relative // self.stanza_height

        if 0 <= stanza_index < len(self.stanzas):
            stanza_top = self.canvas_top_margin + stanza_index * self.stanza_height
            staff_top = stanza_top + self.staff_top

            staff_y = self.get_nearest_staff_y(event.y, staff_top)
            x = event.x

            note_type = self.note_var.get()
            modifier = self.modifier_var.get()
            stem_dir = "up"
            octave = self.octave

            self.stanzas[stanza_index].append((x, staff_y - stanza_top, note_type, modifier, stem_dir, octave))
            self.draw_all_stanzas()

    def add_stanza(self):
        # Add new blank staff
        self.stanzas.append([])
        self.draw_all_stanzas()

    def clear_sheet(self):
        # Clear all notes
        self.stanzas = [[]]
        self.draw_all_stanzas()

    def save_notes(self):
        # Save notes to JSON file
        file_path = filedialog.asksaveasfilename(defaultextension=".json", filetypes=[("JSON Files", "*.json")], initialdir=os.getcwd())
        if file_path:
            with open(file_path, "w") as f:
                json.dump(self.stanzas, f, indent=4)
            messagebox.showinfo("Saved", f"Music sheet saved to {file_path}")

    def load_notes(self):
        # Load notes from JSON file
        file_path = filedialog.askopenfilename(defaultextension=".json", filetypes=[("JSON Files", "*.json")], initialdir=os.getcwd())
        if not file_path:
            return
        with open(file_path, "r") as f:
            self.stanzas = json.load(f)
        self.draw_all_stanzas()

    def close(self):
        # Close the widget
        self.destroy()
        if self.on_close:
            self.on_close()

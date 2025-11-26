import tkinter as tk
from tkinter import font as tkfont, ttk, messagebox, filedialog, messagebox
from tksheet import Sheet
import os, json, math
from sympy import symbols, diff, integrate, sin, cos, tan, cot, sec, csc, Rational, sympify
from View import *
from Model import *

'''
Controller
'''
class NotesManager:
    def __init__(self, root):
        self.root = root
        self.root.title("Notes Manager")
        self.root.geometry("1280x720")
        self.root.minsize(800, 500)

        self.handler = TextNotebookHandler()  # Handles file I/O
        self.open_tabs = {}  # Tracks opened notebook tabs

        self.available_fonts = sorted(set(tkfont.families()))
        self.current_font_family = tk.StringVar(value="Arial")
        self.current_font_size = tk.IntVar(value=12)

        self.current_calculator = None  # Calculator widget instance
        self.current_planner = None  # Planner widget instance

        if not os.path.exists(META_DIR):
            os.makedirs(META_DIR)

        self.buildLayout()  # Setup UI
        self.bindShortcuts()  # Setup keyboard shortcuts
        self.loadNotebookList()  # Load existing notebooks

    def buildLayout(self):
        # Setup grid layout
        self.root.grid_rowconfigure(0, weight=1)
        self.root.grid_columnconfigure(1, weight=1)

        # Sidebar
        self.sidebar = tk.Frame(self.root, width=220, bg="#eeeeee", padx=8, pady=8)
        self.sidebar.grid(row=0, column=0, sticky="ns")
        self.sidebar.grid_propagate(False)

        self.notebookListBox = tk.Listbox(self.sidebar, font=("Arial", 11))
        self.notebookListBox.pack(fill="both", expand=True, pady=(0, 10))
        self.notebookListBox.bind("<<ListboxSelect>>", self.onNotebookListClick)

        self.createEntry = tk.Entry(self.sidebar)
        self.createEntry.pack(fill="x", pady=(0, 5))
        self.createEntry.bind("<Return>", self.createNotebook)

        # Main content area
        self.main = tk.Frame(self.root, padx=10, pady=10)
        self.main.grid(row=0, column=1, sticky="nsew")
        self.main.grid_rowconfigure(1, weight=1)
        self.main.grid_columnconfigure(0, weight=1)

        self.createToolbar()
        self.createTabArea()
        self.createCoverPage()

    def createToolbar(self):
        # Toolbar for formatting and tool buttons
        toolbar = tk.Frame(self.main)
        toolbar.grid(row=0, column=0, sticky="ew", pady=(0, 8))
        toolbar.grid_columnconfigure(10, weight=1)

        tk.Label(toolbar, text="Font:").grid(row=0, column=0, sticky="w")
        font_cb = ttk.Combobox(toolbar, textvariable=self.current_font_family, values=self.available_fonts,
                               state="readonly", width=15)
        font_cb.grid(row=0, column=1, padx=(5, 15))
        font_cb.bind("<<ComboboxSelected>>", lambda e: self.applyFont())

        tk.Label(toolbar, text="Size:").grid(row=0, column=2, sticky="w")
        font_size = tk.Spinbox(toolbar, from_=8, to=72, textvariable=self.current_font_size, width=5)
        font_size.grid(row=0, column=3, padx=(5, 15))
        font_size.bind("<Return>", lambda e: self.applyFont())

        # Style and feature buttons
        tk.Button(toolbar, text="B", width=3, command=lambda: self.applyStyle("bold")).grid(row=0, column=4, padx=(0, 5))
        tk.Button(toolbar, text="I", width=3, command=lambda: self.applyStyle("italic")).grid(row=0, column=5, padx=(0, 5))
        tk.Button(toolbar, text="U", width=3, command=lambda: self.applyStyle("underline")).grid(row=0, column=6, padx=(0, 5))
        tk.Button(toolbar, text="💾", width=3, command=self.saveCurrentTab).grid(row=0, column=7, padx=(20, 0))
        tk.Button(toolbar, text="↶", width=3, command=self.undoAction).grid(row=0, column=8, padx=(5, 5))
        tk.Button(toolbar, text="↷", width=3, command=self.redoAction).grid(row=0, column=9, padx=(0, 5))
        tk.Button(toolbar, text="🧮", width=3, command=self.toggleCalculator).grid(row=0, column=10, padx=(5, 5))
        tk.Button(toolbar, text="🎼", width=3, command=self.openMusicSheet).grid(row=0, column=11, padx=(5, 5))
        tk.Button(toolbar, text="📊", width=3, command=self.openSpreadsheet).grid(row=0, column=12, padx=(5, 5))
        tk.Button(toolbar, text="📅", width=3, command=self.togglePlanner).grid(row=0, column=13, padx=(5, 5))
        tk.Button(toolbar, text="❌", width=3, command=self.closeAllWidgets).grid(row=0, column=14, padx=(5, 5))

    def createTabArea(self):
        self.tabControl = ttk.Notebook(self.main)
        self.tabControl.grid(row=1, column=0, sticky="nsew")

    def createCoverPage(self):
        # Welcome cover page when no tabs are open
        self.coverPage = tk.Frame(self.main)
        self.coverPage.grid(row=1, column=0, sticky="nsew")
        self.coverPage.grid_rowconfigure(0, weight=1)
        self.coverPage.grid_columnconfigure(0, weight=1)

        title_font = tkfont.Font(family="Segoe Script", size=48, weight="bold")
        subtitle_font = tkfont.Font(family="Arial", size=20)

        tk.Label(self.coverPage, text="Project: Banana", font=title_font, fg="#FFA500").grid(row=0, column=0, pady=(100, 20))
        tk.Label(self.coverPage, text="Made by BananaOS", font=subtitle_font).grid(row=1, column=0)

    def bindShortcuts(self):
        # Keyboard shortcuts for formatting and tools
        self.root.bind("<Control-b>", lambda e: self.applyStyle("bold"))
        self.root.bind("<Control-i>", lambda e: self.applyStyle("italic"))
        self.root.bind("<Control-u>", lambda e: self.applyStyle("underline"))
        self.root.bind("<Control-s>", lambda e: self.openSpreadsheet())

    def applyFont(self):
        # Apply selected font to highlighted text
        selected_tab = self.tabControl.select()
        if not selected_tab:
            return

        text_widget = None
        for info in self.open_tabs.values():
            if str(info["tab"]) == selected_tab:
                text_widget = info["text"]
                break

        if not isinstance(text_widget, tk.Text):
            return

        try:
            start = text_widget.index("sel.first")
            end = text_widget.index("sel.last")
        except tk.TclError:
            return

        current_tags = text_widget.tag_names("sel.first")

        new_font = tkfont.Font(family=self.current_font_family.get(), size=self.current_font_size.get())

        font_family = self.current_font_family.get()
        font_size = self.current_font_size.get()
        tag_name = f"font_{font_family}_{font_size}"

        if tag_name not in text_widget.tag_names():
            new_font = tkfont.Font(family=font_family, size=font_size)
            text_widget.tag_configure(tag_name, font=new_font)

        for tag in current_tags:
            if tag.startswith("font_"):
                text_widget.tag_remove(tag, start, end)

        text_widget.tag_add(tag_name, start, end)

    def updateFontTags(self, text_widget):
        # Reapply font settings for bold/italic/underline tags
        font_family = self.current_font_family.get()
        try:
            font_size = int(self.current_font_size.get())
        except ValueError:
            font_size = 12

        for tag in text_widget.tag_names():
            font = tkfont.Font(family=font_family, size=font_size)
            if "bold" in tag:
                font.configure(weight="bold")
            if "italic" in tag:
                font.configure(slant="italic")
            if "underline" in tag:
                font.configure(underline=1)
            if tag in ("bold", "italic", "underline", "font_settings"):
                text_widget.tag_configure(tag, font=font)

    def applyStyle(self, style):
        # Toggle bold/italic/underline styling
        current_tab = self.tabControl.select()
        for data in self.open_tabs.values():
            if str(data['tab']) == current_tab:
                text_widget = data['text']
                try:
                    start = text_widget.index("sel.first")
                    end = text_widget.index("sel.last")
                except tk.TclError:
                    return

                if style in text_widget.tag_names("sel.first"):
                    text_widget.tag_remove(style, start, end)
                else:
                    text_widget.tag_add(style, start, end)

                self.updateFontTags(text_widget)

    def loadNotebookList(self):
        # Populate sidebar with notebook names from files
        for file in os.listdir(META_DIR):
            if file.endswith(".txt"):
                name = file[:-4]
                self.notebookListBox.insert("end", name)

    def createNotebook(self, event):
        # Create new notebook file and open it
        name = self.createEntry.get().strip().title()
        if not name:
            return
        if name in self.open_tabs or name in self.notebookListBox.get(0, "end"):
            messagebox.showinfo("Info", f"Notebook '{name}' already exists.")
        else:
            path = os.path.join(META_DIR, f"{name}.txt")
            self.handler.save(path, "")
            self.notebookListBox.insert("end", name)
            self.createEntry.delete(0, "end")
            self.openNotebook(name)

        def openNotebook(self, name):
            # Opens notebook tab or reloads it based on saved layout type
            if name in self.open_tabs:
                self.tabControl.select(self.open_tabs[name]['tab'])
                return

            self.coverPage.grid_forget()
            frame = tk.Frame(self.tabControl)
            layout_type = load_layout_meta(name)

            if layout_type == "cornell":
                widget = CornellNotesFrame(frame)
            elif layout_type == "eisenhower":
                widget = EisenhowerMatrixFrame(frame)
            else:
                widget = tk.Text(frame, wrap="word", undo=True, padx=10, pady=10, relief="flat", bg="#ffffff")
                content = self.handler.load(os.path.join(META_DIR, f"{name}.txt"))
                widget.insert("1.0", content)
                widget.bind("<<Modified>>", lambda e, t=widget: self.checkForTriggers(t))

                base_font = tkfont.Font(font=widget.cget("font"))
                bold_font = tkfont.Font(font=widget.cget("font"))
                bold_font.configure(weight="bold")

                italic_font = tkfont.Font(font=widget.cget("font"))
                italic_font.configure(slant="italic")

                widget.tag_configure("bold", font=bold_font)
                widget.tag_configure("italic", font=italic_font)
                widget.tag_configure("underline", underline=True)

            if widget and frame and name:
                widget.pack(fill="both", expand=True)
                self.tabControl.add(frame, text=name)
                self.open_tabs[name] = {
                    "tab": frame,
                    "text": widget
                }
                self.tabControl.select(frame)

        def onNotebookListClick(self, event):
            # Opens notebook when clicked in sidebar list
            selection = self.notebookListBox.curselection()
            if selection:
                name = self.notebookListBox.get(selection[0])
                self.openNotebook(name)

        def saveCurrentTab(self):
            # Saves current tab content to file
            current_tab = self.tabControl.select()
            for name, data in self.open_tabs.items():
                if str(data['tab']) == current_tab:
                    content = data['text'].get("1.0", "end").strip()
                    self.handler.save(os.path.join(META_DIR, f"{name}.txt"), content)
                    messagebox.showinfo("Saved", f"Notebook '{name}' saved.")
                    break

        def undoAction(self):
            # Undo last action in current tab
            current_tab = self.tabControl.select()
            for data in self.open_tabs.values():
                if str(data['tab']) == current_tab:
                    try:
                        data['text'].edit_undo()
                    except:
                        pass

        def redoAction(self):
            # Redo last undone action in current tab
            current_tab = self.tabControl.select()
            for data in self.open_tabs.values():
                if str(data['tab']) == current_tab:
                    try:
                        data['text'].edit_redo()
                    except:
                        pass

        def checkForTriggers(self, text_widget):
            # Detects command strings to switch layout type (e.g. /cornell)
            text_widget.edit_modified(False)
            content = text_widget.get("1.0", "end").strip()

            current_tab = self.tabControl.select()
            current_notebook_name = None
            for name, data in self.open_tabs.items():
                if str(data['tab']) == current_tab:
                    current_notebook_name = name
                    break

            if not current_notebook_name:
                return

            triggers = {
                "/cornell": ("cornell", "Cornell Notes"),
                "/matrix": ("matrix", "Eisenhower Matrix"),
                "/smart": ("smart", "SMART Goals"),
                "/swot": ("swot", "SWOT Analysis"),
                "/kwl": ("kwl", "KWL Chart"),
                "/decision": ("decision", "Decision Matrix"),
                "/kanban": ("kanban", "Kanban Board"),
            }

            for command, (layout_key, layout_name) in triggers.items():
                if content.startswith(command):
                    save_layout_meta(current_notebook_name, layout_key)
                    messagebox.showinfo("Layout Set", f"'{current_notebook_name}' set to {layout_name} format.")
                    self.tabControl.forget(self.open_tabs[current_notebook_name]['tab'])
                    del self.open_tabs[current_notebook_name]
                    self.openNotebook(current_notebook_name)
                    return

        def toggleCalculator(self):
            # Show/hide scientific calculator
            if self.current_calculator:
                self.current_calculator.grid_forget()
                self.current_calculator = None
            else:
                self.current_calculator = SciCalculator(self.root)
                self.current_calculator.grid(row=1, column=1, sticky="nsew", padx=(10, 0))

        def togglePlanner(self):
            # Show/hide weekly planner
            if self.current_planner:
                self.current_planner.grid_forget()
                self.current_planner = None
            else:
                self.current_planner = WeeklyPlannerWindow(master=self.root)
                self.current_planner.grid(row=1, column=1, sticky="nsew", padx=(10, 0))

        def openSpreadsheet(self):
            # Open spreadsheet widget and hide cover/tab
            self.coverPage.grid_forget()
            self.tabControl.grid_remove()
            self.closeAllWidgets()

            if not hasattr(self, 'spreadsheet_frame') or not self.spreadsheet_frame.winfo_exists():
                self.spreadsheet_frame = Spreadsheet(self.main, on_close=self.closeSpreadsheet)
                self.spreadsheet_frame.grid(row=1, column=0, sticky="nsew")
            else:
                self.spreadsheet_frame.grid(row=1, column=0, sticky="nsew")

        def closeSpreadsheet(self):
            # Close spreadsheet and return to tab view
            if hasattr(self, 'spreadsheet_frame') and self.spreadsheet_frame.winfo_exists():
                self.spreadsheet_frame.grid_forget()
            self.tabControl.grid(row=1, column=0, sticky="nsew")

        def openMusicSheet(self):
            # Open music sheet widget and hide cover/tab
            self.coverPage.grid_forget()
            self.tabControl.grid_remove()
            self.closeAllWidgets()

            if not hasattr(self, 'music_sheet_frame') or not self.music_sheet_frame.winfo_exists():
                self.music_sheet_frame = MusicSheet(self.main, on_close=self.closeMusicSheet)
                self.music_sheet_frame.grid(row=1, column=0, sticky="nsew")
            else:
                self.music_sheet_frame.grid_forget()
                self.music_sheet_frame.grid(row=1, column=0, sticky="nsew")

        def closeMusicSheet(self):
            # Close music sheet and return to tab view
            if hasattr(self, 'music_sheet_frame') and self.music_sheet_frame.winfo_exists():
                self.music_sheet_frame.destroy()
            self.tabControl.grid(row=1, column=0, sticky="nsew")

        def closeAllWidgets(self):
            # Hide any open widgets (planner/calculator)
            if self.current_calculator:
                self.current_calculator.grid_forget()
                self.current_calculator = None
            if self.current_planner:
                self.current_planner.grid_forget()
                self.current_planner = None

    if __name__ == "__main__":
        root = tk.Tk()
        app = NotesManager(root)
        root.mainloop()

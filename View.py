import os, json, math
from sympy import symbols, diff, integrate, sin, cos, tan, cot, sec, csc, Rational, sympify
from Control import *

# Base class for notebook file handlers
class NotebookHandler:
    def save(self, filename, content):
        raise NotImplementedError  # Must be implemented in subclass

    def load(self, filename):
        raise NotImplementedError  # Must be implemented in subclass

# Text file implementation of NotebookHandler
class TextNotebookHandler(NotebookHandler):
    def save(self, filename, content):
        with open(filename, "w", encoding="utf-8") as file:
            file.write(content)

    def load(self, filename):
        try:
            with open(filename, "r", encoding="utf-8") as file:
                return file.read()
        except FileNotFoundError:
            return ""  # Return empty string if file doesn't exist
        except Exception as e:
            print(f"[Load Error] {e}")
            return ""

# Constants for metadata storage
META_DIR = "NOTEBOOKS"
META_SUFFIX = ".meta.json"

# Get full path to a notebook's metadata file
def get_meta_path(name):
    return os.path.join(META_DIR, f"{name}{META_SUFFIX}")

# Save layout type to metadata file
def save_layout_meta(name, layout):
    with open(get_meta_path(name), "w") as f:
        json.dump({"layout": layout}, f)

# Load layout type from metadata file (default to "text")
def load_layout_meta(name):
    try:
        with open(get_meta_path(name), "r") as f:
            return json.load(f).get("layout", "text")
    except:
        return "text"

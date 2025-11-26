import unittest
import tkinter as tk
from unittest.mock import MagicMock, patch
from Control import NotesManager  # Adjust path if needed

class TestNotesManager(unittest.TestCase):
    def setUp(self):
        self.root = tk.Tk()
        self.root.withdraw()  # Hide the window during tests
        self.app = NotesManager(self.root)

    def tearDown(self):
        self.root.destroy()

    def test_instance_created(self):
        """Check if NotesManager instance is created properly."""
        self.assertIsInstance(self.app, NotesManager)

    def test_initial_font_settings(self):
        """Check default font family and size."""
        self.assertEqual(self.app.current_font_family.get(), "Arial")
        self.assertEqual(self.app.current_font_size.get(), 12)

    def test_create_notebook_empty_input(self):
        """Test notebook creation with empty entry field (should do nothing)."""
        self.app.createEntry.insert(0, "")
        event = MagicMock()
        self.app.createNotebook(event)
        self.assertEqual(self.app.notebookListBox.size(), 0)

    def test_create_notebook_duplicate(self):
        """Test creating a notebook with a duplicate name."""
        self.app.createEntry.insert(0, "TestNotebook")
        event = MagicMock()
        self.app.createNotebook(event)
        # Try to create the same notebook again
        self.app.createEntry.insert(0, "TestNotebook")
        with patch('tkinter.messagebox.showinfo') as mock_info:
            self.app.createNotebook(event)
            mock_info.assert_called_once()

    def test_toggle_calculator(self):
        """Toggle calculator on and off."""
        self.app.toggleCalculator()
        self.assertIsNotNone(self.app.current_calculator)
        self.app.toggleCalculator()
        self.assertIsNone(self.app.current_calculator)

    def test_toggle_planner(self):
        """Toggle planner on and off."""
        self.app.togglePlanner()
        self.assertIsNotNone(self.app.current_planner)
        self.app.togglePlanner()
        self.assertIsNone(self.app.current_planner)

if __name__ == '__main__':
    unittest.main()

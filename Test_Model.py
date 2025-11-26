import unittest
import tkinter as tk
from Model import CornellNotesFrame, EisenhowerMatrixFrame, SWOTAnalysisFrame, KWLChartFrame, DecisionMatrixFrame, KanbanBoardFrame, SciCalculator, WeeklyPlannerWindow, Spreadsheet, MusicSheet

class TestCornellNotesFrame(unittest.TestCase):
    def setUp(self):
        self.root = tk.Tk()
        self.frame = CornellNotesFrame(self.root)

    def tearDown(self):
        self.root.destroy()

    def test_initialization(self):
        self.assertIsInstance(self.frame.cue_text, tk.Text)
        self.assertIsInstance(self.frame.notes_text, tk.Text)
        self.assertIsInstance(self.frame.summary_text, tk.Text)

class TestEisenhowerMatrixFrame(unittest.TestCase):
    def setUp(self):
        self.root = tk.Tk()
        self.frame = EisenhowerMatrixFrame(self.root)

    def tearDown(self):
        self.root.destroy()

    def test_initialization(self):
        self.assertEqual(len(self.frame.text_boxes), 4)

    def test_get_matrix_content(self):
        content = self.frame.get_matrix_content()
        self.assertEqual(len(content), 4)

class TestSWOTAnalysisFrame(unittest.TestCase):
    def setUp(self):
        self.root = tk.Tk()
        self.frame = SWOTAnalysisFrame(self.root)

    def tearDown(self):
        self.root.destroy()

    def test_initialization(self):
        self.assertEqual(len(self.frame.text_boxes), 4)

    def test_get_matrix_content(self):
        content = self.frame.get_matrix_content()
        self.assertEqual(len(content), 4)

class TestKWLChartFrame(unittest.TestCase):
    def setUp(self):
        self.root = tk.Tk()
        self.frame = KWLChartFrame(self.root)

    def tearDown(self):
        self.root.destroy()

    def test_initialization(self):
        self.assertEqual(len(self.frame.text_boxes), 3)

    def test_get_kwl_content(self):
        content = self.frame.get_kwl_content()
        self.assertEqual(len(content), 3)

class TestDecisionMatrixFrame(unittest.TestCase):
    def setUp(self):
        self.root = tk.Tk()
        self.frame = DecisionMatrixFrame(self.root)

    def tearDown(self):
        self.root.destroy()

    def test_initialization(self):
        self.assertEqual(len(self.frame.entries), 4)

    def test_get_matrix_data(self):
        data = self.frame.get_matrix_data()
        self.assertEqual(len(data), 4)

class TestKanbanBoardFrame(unittest.TestCase):
    def setUp(self):
        self.root = tk.Tk()
        self.frame = KanbanBoardFrame(self.root)

    def tearDown(self):
        self.root.destroy()

    def test_initialization(self):
        self.assertEqual(len(self.frame.text_boxes), 3)

    def test_get_kanban_content(self):
        content = self.frame.get_kanban_content()
        self.assertEqual(len(content), 3)

class TestSciCalculator(unittest.TestCase):
    def setUp(self):
        self.root = tk.Tk()
        self.calculator = SciCalculator(self.root)

    def tearDown(self):
        self.root.destroy()

    def test_initialization(self):
        self.assertIsInstance(self.calculator.display, tk.Entry)

    def test_evaluate(self):
        self.calculator.display.insert("end", "2 + 2")
        self.calculator.evaluate()
        self.assertEqual(self.calculator.display.get(), "4")

class TestWeeklyPlannerWindow(unittest.TestCase):
    def setUp(self):
        self.root = tk.Tk()
        self.planner = WeeklyPlannerWindow(self.root)

    def tearDown(self):
        self.root.destroy()

    def test_initialization(self):
        self.assertEqual(len(self.planner.text_widgets), 7)

    def test_get_todos(self):
        todos = self.planner.get_todos()
        self.assertEqual(len(todos), 7)

    def test_clear_all(self):
        self.planner.clear_all()
        todos = self.planner.get_todos()
        self.assertTrue(all(text == "" for text in todos.values()))

class TestSpreadsheet(unittest.TestCase):
    def setUp(self):
        self.root = tk.Tk()
        self.spreadsheet = Spreadsheet(self.root)

    def tearDown(self):
        self.root.destroy()

    def test_initialization(self):
        self.assertIsInstance(self.spreadsheet.sheet, object)

    def test_add_row(self):
        initial_rows = len(self.spreadsheet.sheet.get_sheet_data())
        self.spreadsheet.add_row()
        self.assertEqual(len(self.spreadsheet.sheet.get_sheet_data()), initial_rows + 1)

    def test_add_column(self):
        initial_columns = len(self.spreadsheet.sheet.get_sheet_data()[0])
        self.spreadsheet.add_column()
        self.assertEqual(len(self.spreadsheet.sheet.get_sheet_data()[0]), initial_columns + 1)

class TestMusicSheet(unittest.TestCase):
    def setUp(self):
        self.root = tk.Tk()
        self.music_sheet = MusicSheet(self.root)

    def tearDown(self):
        self.root.destroy()

    def test_initialization(self):
        self.assertIsInstance(self.music_sheet.canvas, tk.Canvas)

    def test_add_stanza(self):
        initial_stanzas = len(self.music_sheet.stanzas)
        self.music_sheet.add_stanza()
        self.assertEqual(len(self.music_sheet.stanzas), initial_stanzas + 1)

    def test_clear_sheet(self):
        self.music_sheet.clear_sheet()
        self.assertEqual(len(self.music_sheet.stanzas), 1)

if __name__ == "__main__":
    unittest.main()

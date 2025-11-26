import pytest
import os
import json
from unittest.mock import mock_open, patch
from BananaNote import NotebookHandler, TextNotebookHandler, get_meta_path, save_layout_meta, load_layout_meta, META_DIR, META_SUFFIX

# Helper function to clean up created meta files during tests (AI USED)
@pytest.fixture(autouse=True)
def cleanup_meta_dir():
    # Ensure META_DIR exists before tests that might use it
    if not os.path.exists(META_DIR):
        os.makedirs(META_DIR)
    yield
    # Clean up after tests
    if os.path.exists(META_DIR):
        for file in os.listdir(META_DIR):
            os.remove(os.path.join(META_DIR, file))
        os.rmdir(META_DIR)

#TEST FOR NOTEBOOK HANDLER AND ITS ABRACTMETHODS
def test_notebook_handler_abstract_methods():

    handler = NotebookHandler()
    with pytest.raises(NotImplementedError):
        handler.save("test.txt", "content")
    with pytest.raises(NotImplementedError):
        handler.load("test.txt")

#TEST FOR TEXTNOTEBOOKHANDLER - SAVE
def test_text_notebook_handler_save_success():

    handler = TextNotebookHandler()
    filename = "test_save.txt"
    content = "Hello, world!"
    m_open = mock_open()
    with patch("builtins.open", m_open):
        handler.save(filename, content)
        m_open.assert_called_once_with(filename, "w", encoding="utf-8")
        m_open().write.assert_called_once_with(content)

#TEST FOR TEXTNOTEBOOKHANDLER - LOAD
def test_text_notebook_handler_load_success():

    handler = TextNotebookHandler()
    filename = "test_load.txt"
    content = "Loaded content."
    m_open = mock_open(read_data=content)
    with patch("builtins.open", m_open):
        loaded_content = handler.load(filename)
        m_open.assert_called_once_with(filename, "r", encoding="utf-8")
        assert loaded_content == content

#TEST FOR TEXTNOTEBOOKHANDLER - FileNotFoundError
def test_text_notebook_handler_load_file_not_found():
    handler = TextNotebookHandler()
    filename = "non_existent_file.txt"
    with patch("builtins.open", side_effect=FileNotFoundError):
        loaded_content = handler.load(filename)
        assert loaded_content == ""

#TEST FOR TEXTNOTEBOOKHANDLER - EXCEPTION
def test_text_notebook_handler_load_other_exception():
    handler = TextNotebookHandler()
    filename = "error_file.txt"
    with patch("builtins.open", side_effect=Exception("Permission denied")):
        loaded_content = handler.load(filename)
        assert loaded_content == ""

#TEST FOR META_DIR - PATH
def test_get_meta_path():
    name = "MyNotebook"
    expected_path = os.path.join(META_DIR, f"{name}{META_SUFFIX}")
    assert get_meta_path(name) == expected_path

#TEST FOR SAVE_LAYOUT_META - SUCCESS
def test_save_layout_meta_success():
    name = "TestNote"
    layout = "cornell"
    expected_meta_path = os.path.join(META_DIR, f"{name}{META_SUFFIX}")

    # Ensure the META_DIR exists for the test
    os.makedirs(META_DIR, exist_ok=True)

    save_layout_meta(name, layout)

    assert os.path.exists(expected_meta_path)
    with open(expected_meta_path, "r") as f:
        data = json.load(f)
        assert data == {"layout": layout}

#TEST FOR LOAD_LAYOUT_META - SUCCESS
def test_load_layout_meta_success():
    name = "LoadedNote"
    layout = "eisenhower"
    meta_data = {"layout": layout}
    expected_meta_path = os.path.join(META_DIR, f"{name}{META_SUFFIX}")

    # Ensure the META_DIR exists and create a dummy meta file
    os.makedirs(META_DIR, exist_ok=True)
    with open(expected_meta_path, "w") as f:
        json.dump(meta_data, f)

    loaded_layout = load_layout_meta(name)
    assert loaded_layout == layout

#TEST FOR LOAD_LAYOUT_META - FILE_NOT_FOUND
def test_load_layout_meta_file_not_found():
    name = "NonExistentMeta"
    assert load_layout_meta(name) == "text"

#TEST FOR LOAD_LAYOUT_META - INVALID_JSON
def test_load_layout_meta_invalid_json():
    name = "InvalidJsonMeta"
    expected_meta_path = os.path.join(META_DIR, f"{name}{META_SUFFIX}")

    # Ensure the META_DIR exists and create an invalid JSON meta file
    os.makedirs(META_DIR, exist_ok=True)
    with open(expected_meta_path, "w") as f:
        f.write("{{invalid json")

    assert load_layout_meta(name) == "text"

#TEST FOR LOAD_LAYOUT_META - MISSING_LAYOUT_KEY
def test_load_layout_meta_missing_layout_key():
    name = "MissingLayoutKey"
    meta_data = {"other_key": "some_value"}
    expected_meta_path = os.path.join(META_DIR, f"{name}{META_SUFFIX}")

    # Ensure the META_DIR exists and create a meta file without 'layout' key
    os.makedirs(META_DIR, exist_ok=True)
    with open(expected_meta_path, "w") as f:
        json.dump(meta_data, f)

    assert load_layout_meta(name) == "text"
"""
Integration tests for the view todos flow in the Todo CLI application.
"""

import io
import sys
from unittest.mock import patch
from src.storage import TodoStorage
from src.cli import TodoCLI


def test_view_todos_empty_list():
    """Test viewing todos when the list is empty."""
    storage = TodoStorage()
    cli = TodoCLI(storage)
    
    # Capture the printed output
    captured_output = io.StringIO()
    sys.stdout = captured_output
    
    # Call the view_todos method
    cli.view_todos()
    
    # Restore stdout
    sys.stdout = sys.__stdout__
    
    # Verify output contains the "no todos found" message
    output = captured_output.getvalue()
    assert "No todos found" in output


def test_view_todos_single_todo():
    """Test viewing todos when there is one todo."""
    storage = TodoStorage()
    cli = TodoCLI(storage)
    
    # Add a todo
    storage.add_todo("Test Todo", "Test Description")
    
    # Capture the printed output
    captured_output = io.StringIO()
    sys.stdout = captured_output
    
    # Call the view_todos method
    cli.view_todos()
    
    # Restore stdout
    sys.stdout = sys.__stdout__
    
    # Verify output contains the todo information
    output = captured_output.getvalue()
    assert "ID: 1" in output
    assert "Test Todo" in output
    assert "Test Description" in output
    assert "Incomplete" in output  # Default status is incomplete


def test_view_todos_multiple_todos():
    """Test viewing todos when there are multiple todos."""
    storage = TodoStorage()
    cli = TodoCLI(storage)
    
    # Add multiple todos
    storage.add_todo("First Todo", "Description 1")
    storage.add_todo("Second Todo", "Description 2")
    
    # Capture the printed output
    captured_output = io.StringIO()
    sys.stdout = captured_output
    
    # Call the view_todos method
    cli.view_todos()
    
    # Restore stdout
    sys.stdout = sys.__stdout__
    
    # Verify output contains both todos
    output = captured_output.getvalue()
    assert "First Todo" in output
    assert "Second Todo" in output
    assert "Description 1" in output
    assert "Description 2" in output
    assert output.count("ID:") == 2  # Two IDs should be printed


def test_view_todos_with_completed_status():
    """Test viewing todos when some are completed."""
    storage = TodoStorage()
    cli = TodoCLI(storage)
    
    # Add a todo and mark it as complete
    new_todo = storage.add_todo("Test Todo", "Test Description")
    storage.update_todo_status(new_todo.id, True)  # Mark as complete
    
    # Capture the printed output
    captured_output = io.StringIO()
    sys.stdout = captured_output
    
    # Call the view_todos method
    cli.view_todos()
    
    # Restore stdout
    sys.stdout = sys.__stdout__
    
    # Verify output shows the todo as complete
    output = captured_output.getvalue()
    assert "Test Todo" in output
    assert "Complete" in output
"""
End-to-end integration tests for the Todo CLI application.
"""

import io
import sys
from unittest.mock import patch
from src.storage import TodoStorage
from src.cli import TodoCLI


def test_complete_app_flow():
    """Test a complete flow of using the application."""
    storage = TodoStorage()
    cli = TodoCLI(storage)
    
    # Test adding a todo
    user_inputs = iter(["1", "First Todo", "Description for first todo", "6"])  # 6 to exit
    
    with patch('builtins.input', lambda _: next(user_inputs)):
        # Capture the printed output
        captured_output = io.StringIO()
        sys.stdout = captured_output
        
        # Call the CLI run method
        cli.run()
        
        # Restore stdout
        sys.stdout = sys.__stdout__
        
        # Verify output contains the success message
        output = captured_output.getvalue()
        assert "Todo added with ID: 1" in output
    
    # Verify the todo was actually added to storage
    todos = storage.get_all_todos()
    assert len(todos) == 1
    assert todos[0].title == "First Todo"
    assert todos[0].description == "Description for first todo"
    assert todos[0].completed is False


def test_multiple_operations_flow():
    """Test multiple operations in sequence."""
    storage = TodoStorage()
    
    # Add a todo
    todo = storage.add_todo("Test Todo", "Test Description")
    assert todo.id == 1
    
    # Update the todo
    updated = storage.update_todo(todo.id, title="Updated Todo")
    assert updated.title == "Updated Todo"
    
    # Mark as complete
    completed = storage.update_todo_status(todo.id, True)
    assert completed.completed is True
    
    # Verify final state
    final_todo = storage.get_todo(todo.id)
    assert final_todo.title == "Updated Todo"
    assert final_todo.description == "Test Description"
    assert final_todo.completed is True
    
    # Delete the todo
    result = storage.delete_todo(todo.id)
    assert result is True
    
    # Verify it's gone
    assert storage.get_todo(todo.id) is None
    assert len(storage.get_all_todos()) == 0


def test_menu_navigation():
    """Test navigating through the menu options."""
    storage = TodoStorage()
    cli = TodoCLI(storage)
    
    # Add a todo first
    storage.add_todo("Test Todo", "Test Description")
    
    # Mock user inputs: view todos (2), then exit (6)
    user_inputs = iter(["2", "6"])
    
    with patch('builtins.input', lambda _: next(user_inputs)):
        # Capture the printed output
        captured_output = io.StringIO()
        sys.stdout = captured_output
        
        # Call the CLI run method
        cli.run()
        
        # Restore stdout
        sys.stdout = sys.__stdout__
        
        # Verify output contains the todo information
        output = captured_output.getvalue()
        assert "Test Todo" in output
        assert "Test Description" in output


def test_error_handling_in_cli():
    """Test CLI error handling for invalid inputs."""
    storage = TodoStorage()
    cli = TodoCLI(storage)
    
    # Mock user inputs: invalid menu option, then exit (6)
    user_inputs = iter(["99", "6"])  # 99 is not a valid menu option
    
    with patch('builtins.input', lambda _: next(user_inputs)):
        # Capture the printed output
        captured_output = io.StringIO()
        sys.stdout = captured_output
        
        # Call the CLI run method
        cli.run()
        
        # Restore stdout
        sys.stdout = sys.__stdout__
        
        # Verify output contains the error message
        output = captured_output.getvalue()
        assert "Error: Invalid option" in output
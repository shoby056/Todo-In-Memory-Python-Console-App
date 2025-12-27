"""
Integration tests for the delete todo flow in the Todo CLI application.
"""

import io
import sys
from unittest.mock import patch
from src.storage import TodoStorage
from src.cli import TodoCLI


def test_delete_todo_flow():
    """Test deleting a todo through the CLI."""
    storage = TodoStorage()
    cli = TodoCLI(storage)
    
    # Add a todo first
    new_todo = storage.add_todo("Test Todo", "Test Description")
    
    # Verify the todo exists
    assert storage.get_todo(new_todo.id) is not None
    
    # Mock user inputs: todo ID and confirmation 'y'
    user_inputs = iter([str(new_todo.id), "y"])
    
    with patch('builtins.input', lambda _: next(user_inputs)):
        # Capture the printed output
        captured_output = io.StringIO()
        sys.stdout = captured_output
        
        # Call the delete_todo method
        cli.delete_todo()
        
        # Restore stdout
        sys.stdout = sys.__stdout__
        
        # Verify output contains the success message
        output = captured_output.getvalue()
        assert "Todo deleted successfully" in output
    
    # Verify the todo was actually deleted from storage
    assert storage.get_todo(new_todo.id) is None


def test_delete_todo_cancel_confirmation():
    """Test canceling the deletion through the CLI."""
    storage = TodoStorage()
    cli = TodoCLI(storage)
    
    # Add a todo first
    new_todo = storage.add_todo("Test Todo", "Test Description")
    
    # Verify the todo exists
    assert storage.get_todo(new_todo.id) is not None
    
    # Mock user inputs: todo ID and confirmation 'n' to cancel
    user_inputs = iter([str(new_todo.id), "n"])
    
    with patch('builtins.input', lambda _: next(user_inputs)):
        # Capture the printed output
        captured_output = io.StringIO()
        sys.stdout = captured_output
        
        # Call the delete_todo method
        cli.delete_todo()
        
        # Restore stdout
        sys.stdout = sys.__stdout__
        
        # Verify output contains the cancellation message
        output = captured_output.getvalue()
        assert "Deletion cancelled" in output
    
    # Verify the todo still exists in storage
    assert storage.get_todo(new_todo.id) is not None


def test_delete_todo_nonexistent_id():
    """Test deleting a todo with a non-existent ID."""
    storage = TodoStorage()
    cli = TodoCLI(storage)
    
    # Mock user inputs: invalid todo ID and confirmation 'y'
    user_inputs = iter(["999", "y"])
    
    with patch('builtins.input', lambda _: next(user_inputs)):
        # Capture the printed output
        captured_output = io.StringIO()
        sys.stdout = captured_output
        
        # Call the delete_todo method
        cli.delete_todo()
        
        # Restore stdout
        sys.stdout = sys.__stdout__
        
        # Verify output contains the error message
        output = captured_output.getvalue()
        assert "Error: Todo with ID 999 not found" in output


def test_delete_todo_invalid_id_format():
    """Test deleting a todo with an invalid ID format."""
    storage = TodoStorage()
    cli = TodoCLI(storage)
    
    # Mock user inputs: invalid ID format (non-numeric)
    user_inputs = iter(["abc", "y"])
    
    with patch('builtins.input', lambda _: next(user_inputs)):
        # Capture the printed output
        captured_output = io.StringIO()
        sys.stdout = captured_output
        
        # Call the delete_todo method
        cli.delete_todo()
        
        # Restore stdout
        sys.stdout = sys.__stdout__
        
        # Verify output contains the error message
        output = captured_output.getvalue()
        assert "Error: Invalid ID format" in output or "Error:" in output
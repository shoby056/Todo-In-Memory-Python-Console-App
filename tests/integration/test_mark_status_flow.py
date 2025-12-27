"""
Integration tests for the mark complete/incomplete flow in the Todo CLI application.
"""

import io
import sys
from unittest.mock import patch
from src.storage import TodoStorage
from src.cli import TodoCLI


def test_mark_complete_flow():
    """Test marking a todo as complete through the CLI."""
    storage = TodoStorage()
    cli = TodoCLI(storage)
    
    # Add a todo first
    new_todo = storage.add_todo("Test Todo", "Test Description")
    
    # Mock user inputs: todo ID and 'C' for complete
    user_inputs = iter([str(new_todo.id), "C"])
    
    with patch('builtins.input', lambda _: next(user_inputs)):
        # Capture the printed output
        captured_output = io.StringIO()
        sys.stdout = captured_output
        
        # Call the mark_complete_incomplete method
        cli.mark_complete_incomplete()
        
        # Restore stdout
        sys.stdout = sys.__stdout__
        
        # Verify output contains the success message
        output = captured_output.getvalue()
        assert "Todo marked as Complete" in output
    
    # Verify the todo status was actually updated in storage
    updated_todo = storage.get_todo(new_todo.id)
    assert updated_todo is not None
    assert updated_todo.completed is True


def test_mark_incomplete_flow():
    """Test marking a todo as incomplete through the CLI."""
    storage = TodoStorage()
    cli = TodoCLI(storage)
    
    # Add a todo and mark it as complete first
    new_todo = storage.add_todo("Test Todo", "Test Description")
    storage.update_todo_status(new_todo.id, True)  # Mark as complete
    
    # Verify it's complete
    todo = storage.get_todo(new_todo.id)
    assert todo.completed is True
    
    # Mock user inputs: todo ID and 'I' for incomplete
    user_inputs = iter([str(new_todo.id), "I"])
    
    with patch('builtins.input', lambda _: next(user_inputs)):
        # Capture the printed output
        captured_output = io.StringIO()
        sys.stdout = captured_output
        
        # Call the mark_complete_incomplete method
        cli.mark_complete_incomplete()
        
        # Restore stdout
        sys.stdout = sys.__stdout__
        
        # Verify output contains the success message
        output = captured_output.getvalue()
        assert "Todo marked as Incomplete" in output
    
    # Verify the todo status was actually updated in storage
    updated_todo = storage.get_todo(new_todo.id)
    assert updated_todo is not None
    assert updated_todo.completed is False


def test_mark_status_invalid_id():
    """Test marking status for a non-existent todo ID."""
    storage = TodoStorage()
    cli = TodoCLI(storage)
    
    # Mock user inputs: invalid todo ID
    user_inputs = iter(["999", "C"])
    
    with patch('builtins.input', lambda _: next(user_inputs)):
        # Capture the printed output
        captured_output = io.StringIO()
        sys.stdout = captured_output
        
        # Call the mark_complete_incomplete method
        cli.mark_complete_incomplete()
        
        # Restore stdout
        sys.stdout = sys.__stdout__
        
        # Verify output contains the error message
        output = captured_output.getvalue()
        assert "Error: Todo with ID 999 not found" in output


def test_mark_status_invalid_choice():
    """Test marking status with an invalid choice."""
    storage = TodoStorage()
    cli = TodoCLI(storage)
    
    # Add a todo first
    new_todo = storage.add_todo("Test Todo", "Test Description")
    
    # Mock user inputs: todo ID and invalid choice
    user_inputs = iter([str(new_todo.id), "X"])  # X is not C or I
    
    with patch('builtins.input', lambda _: next(user_inputs)):
        # Capture the printed output
        captured_output = io.StringIO()
        sys.stdout = captured_output
        
        # Call the mark_complete_incomplete method
        cli.mark_complete_incomplete()
        
        # Restore stdout
        sys.stdout = sys.__stdout__
        
        # Verify output contains the error message
        output = captured_output.getvalue()
        assert "Error: Invalid choice" in output or "Error:" in output
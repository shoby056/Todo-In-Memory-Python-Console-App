"""
Integration tests for the update todo flow in the Todo CLI application.
"""

import io
import sys
from unittest.mock import patch
from src.storage import TodoStorage
from src.cli import TodoCLI


def test_update_todo_title_flow():
    """Test updating a todo's title through the CLI."""
    storage = TodoStorage()
    cli = TodoCLI(storage)
    
    # Add a todo first
    original_todo = storage.add_todo("Original Title", "Original Description")
    
    # Mock user inputs: todo ID, new title, and empty description to keep original
    user_inputs = iter([str(original_todo.id), "New Title", ""])
    
    with patch('builtins.input', lambda _: next(user_inputs)):
        # Capture the printed output
        captured_output = io.StringIO()
        sys.stdout = captured_output
        
        # Call the update_todo method
        cli.update_todo()
        
        # Restore stdout
        sys.stdout = sys.__stdout__
        
        # Verify output contains the success message
        output = captured_output.getvalue()
        assert "Todo updated successfully" in output
    
    # Verify the todo was actually updated in storage
    updated_todo = storage.get_todo(original_todo.id)
    assert updated_todo is not None
    assert updated_todo.title == "New Title"
    assert updated_todo.description == "Original Description"  # Should remain unchanged


def test_update_todo_description_flow():
    """Test updating a todo's description through the CLI."""
    storage = TodoStorage()
    cli = TodoCLI(storage)
    
    # Add a todo first
    original_todo = storage.add_todo("Original Title", "Original Description")
    
    # Mock user inputs: todo ID, empty title to keep original, and new description
    user_inputs = iter([str(original_todo.id), "", "New Description"])
    
    with patch('builtins.input', lambda prompt: next(user_inputs) if "title" in prompt.lower() else next(user_inputs)):
        # For this test, we'll provide both inputs sequentially
        user_inputs = iter([str(original_todo.id), "", "New Description"])
        
        # Capture the printed output
        captured_output = io.StringIO()
        sys.stdout = captured_output
        
        # Call the update_todo method
        cli.update_todo()
        
        # Restore stdout
        sys.stdout = sys.__stdout__
        
        # Verify output contains the success message
        output = captured_output.getvalue()
        assert "Todo updated successfully" in output
    
    # Verify the todo was actually updated in storage
    updated_todo = storage.get_todo(original_todo.id)
    assert updated_todo is not None
    assert updated_todo.title == "Original Title"  # Should remain unchanged
    assert updated_todo.description == "New Description"


def test_update_todo_both_fields_flow():
    """Test updating both a todo's title and description through the CLI."""
    storage = TodoStorage()
    cli = TodoCLI(storage)
    
    # Add a todo first
    original_todo = storage.add_todo("Original Title", "Original Description")
    
    # Mock user inputs: todo ID, new title, and new description
    user_inputs = iter([str(original_todo.id), "New Title", "New Description"])
    
    with patch('builtins.input', lambda _: next(user_inputs)):
        # Capture the printed output
        captured_output = io.StringIO()
        sys.stdout = captured_output
        
        # Call the update_todo method
        cli.update_todo()
        
        # Restore stdout
        sys.stdout = sys.__stdout__
        
        # Verify output contains the success message
        output = captured_output.getvalue()
        assert "Todo updated successfully" in output
    
    # Verify the todo was actually updated in storage
    updated_todo = storage.get_todo(original_todo.id)
    assert updated_todo is not None
    assert updated_todo.title == "New Title"
    assert updated_todo.description == "New Description"


def test_update_todo_nonexistent_id():
    """Test updating a todo with a non-existent ID."""
    storage = TodoStorage()
    cli = TodoCLI(storage)
    
    # Mock user inputs: invalid todo ID
    user_inputs = iter(["999", "New Title", "New Description"])
    
    with patch('builtins.input', lambda _: next(user_inputs)):
        # Capture the printed output
        captured_output = io.StringIO()
        sys.stdout = captured_output
        
        # Call the update_todo method
        cli.update_todo()
        
        # Restore stdout
        sys.stdout = sys.__stdout__
        
        # Verify output contains the error message
        output = captured_output.getvalue()
        assert "Error: Todo with ID 999 not found" in output


def test_update_todo_invalid_id_format():
    """Test updating a todo with an invalid ID format."""
    storage = TodoStorage()
    cli = TodoCLI(storage)
    
    # Mock user inputs: invalid ID format (non-numeric)
    user_inputs = iter(["abc", "New Title", "New Description"])
    
    with patch('builtins.input', lambda _: next(user_inputs)):
        # Capture the printed output
        captured_output = io.StringIO()
        sys.stdout = captured_output
        
        # Call the update_todo method
        cli.update_todo()
        
        # Restore stdout
        sys.stdout = sys.__stdout__
        
        # Verify output contains the error message
        output = captured_output.getvalue()
        assert "Error: Invalid ID format" in output or "Error:" in output
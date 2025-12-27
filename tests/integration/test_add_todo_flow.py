"""
Integration tests for the add todo flow in the Todo CLI application.
"""

import io
import sys
from unittest.mock import patch
from src.storage import TodoStorage
from src.cli import TodoCLI


def test_add_todo_flow_integration():
    """Test the complete flow of adding a todo through the CLI."""
    storage = TodoStorage()
    cli = TodoCLI(storage)
    
    # Mock user inputs: title and description
    user_inputs = iter(["Test Todo", "Test Description"])
    
    with patch('builtins.input', lambda _: next(user_inputs)):
        # Capture the printed output
        captured_output = io.StringIO()
        sys.stdout = captured_output
        
        # Call the add_todo method
        cli.add_todo()
        
        # Restore stdout
        sys.stdout = sys.__stdout__
        
        # Verify output contains the success message
        output = captured_output.getvalue()
        assert "Todo added with ID:" in output
    
    # Verify the todo was actually added to storage
    todos = storage.get_all_todos()
    assert len(todos) == 1
    assert todos[0].title == "Test Todo"
    assert todos[0].description == "Test Description"
    assert todos[0].completed is False


def test_add_todo_with_empty_description_flow():
    """Test adding a todo with an empty description through the CLI."""
    storage = TodoStorage()
    cli = TodoCLI(storage)
    
    # Mock user inputs: title and empty description
    user_inputs = iter(["Test Todo", ""])
    
    with patch('builtins.input', lambda _: next(user_inputs)):
        # Capture the printed output
        captured_output = io.StringIO()
        sys.stdout = captured_output
        
        # Call the add_todo method
        cli.add_todo()
        
        # Restore stdout
        sys.stdout = sys.__stdout__
        
        # Verify output contains the success message
        output = captured_output.getvalue()
        assert "Todo added with ID:" in output
    
    # Verify the todo was actually added to storage
    todos = storage.get_all_todos()
    assert len(todos) == 1
    assert todos[0].title == "Test Todo"
    assert todos[0].description == ""
    assert todos[0].completed is False


def test_add_todo_with_empty_title_error():
    """Test that adding a todo with an empty title shows an error."""
    storage = TodoStorage()
    cli = TodoCLI(storage)
    
    # Mock user inputs: empty title
    user_inputs = iter(["", "Test Description"])
    
    with patch('builtins.input', lambda _: next(user_inputs)):
        # Capture the printed output
        captured_output = io.StringIO()
        sys.stdout = captured_output
        
        # Call the add_todo method
        cli.add_todo()
        
        # Restore stdout
        sys.stdout = sys.__stdout__
        
        # Verify output contains the error message
        output = captured_output.getvalue()
        assert "Error: Title is required" in output
    
    # Verify no todo was added to storage
    todos = storage.get_all_todos()
    assert len(todos) == 0
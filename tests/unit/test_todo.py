"""
Unit tests for the Todo model in the Todo CLI application.
"""

import pytest
from src.todo import Todo


def test_todo_creation_with_valid_data():
    """Test creating a Todo with valid data."""
    todo = Todo(id=1, title="Test Todo", description="Test Description", completed=False)
    
    assert todo.id == 1
    assert todo.title == "Test Todo"
    assert todo.description == "Test Description"
    assert todo.completed is False


def test_todo_creation_with_minimal_data():
    """Test creating a Todo with minimal required data."""
    todo = Todo(id=1, title="Test Todo")
    
    assert todo.id == 1
    assert todo.title == "Test Todo"
    assert todo.description == ""
    assert todo.completed is False


def test_todo_creation_with_empty_description():
    """Test creating a Todo with an empty description."""
    todo = Todo(id=1, title="Test Todo", description="")
    
    assert todo.id == 1
    assert todo.title == "Test Todo"
    assert todo.description == ""
    assert todo.completed is False


def test_todo_creation_with_whitespace_title():
    """Test that creating a Todo with only whitespace in title raises ValueError."""
    with pytest.raises(ValueError):
        Todo(id=1, title="   ")


def test_todo_creation_with_empty_title():
    """Test that creating a Todo with empty title raises ValueError."""
    with pytest.raises(ValueError):
        Todo(id=1, title="")


def test_todo_str_representation():
    """Test the string representation of a Todo."""
    todo = Todo(id=1, title="Test Todo", description="Test Description", completed=True)
    expected_str = "ID: 1 | Title: Test Todo | Description: Test Description | Status: Complete"
    
    assert str(todo) == expected_str


def test_todo_to_dict():
    """Test converting a Todo to dictionary."""
    todo = Todo(id=1, title="Test Todo", description="Test Description", completed=True)
    expected_dict = {
        "id": 1,
        "title": "Test Todo",
        "description": "Test Description",
        "completed": True
    }
    
    assert todo.to_dict() == expected_dict
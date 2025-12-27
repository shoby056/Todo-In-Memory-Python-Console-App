"""
Contract tests for the add todo functionality in the Todo CLI application.
"""

import pytest
from src.storage import TodoStorage


def test_add_todo_contract():
    """Test the contract for adding a new todo."""
    storage = TodoStorage()
    
    # Test adding a todo with title and description
    title = "Test Todo"
    description = "Test Description"
    
    new_todo = storage.add_todo(title, description)
    
    # Verify the returned todo has the correct attributes
    assert new_todo.id == 1  # First todo should have ID 1
    assert new_todo.title == title
    assert new_todo.description == description
    assert new_todo.completed is False  # Default completion status is False
    
    # Verify the todo is stored in the storage
    stored_todo = storage.get_todo(new_todo.id)
    assert stored_todo is not None
    assert stored_todo.id == new_todo.id
    assert stored_todo.title == new_todo.title
    assert stored_todo.description == new_todo.description
    assert stored_todo.completed == new_todo.completed


def test_add_todo_with_empty_description():
    """Test adding a todo with an empty description."""
    storage = TodoStorage()
    
    title = "Test Todo"
    description = ""
    
    new_todo = storage.add_todo(title, description)
    
    # Verify the returned todo has the correct attributes
    assert new_todo.id == 1
    assert new_todo.title == title
    assert new_todo.description == description
    assert new_todo.completed is False


def test_add_todo_generates_unique_ids():
    """Test that adding multiple todos generates unique IDs."""
    storage = TodoStorage()
    
    # Add first todo
    todo1 = storage.add_todo("First Todo", "Description 1")
    
    # Add second todo
    todo2 = storage.add_todo("Second Todo", "Description 2")
    
    # Verify both todos have unique IDs
    assert todo1.id == 1
    assert todo2.id == 2
    assert todo1.id != todo2.id


def test_add_todo_title_validation():
    """Test that adding a todo with an empty title raises ValueError."""
    storage = TodoStorage()
    
    with pytest.raises(ValueError):
        storage.add_todo("", "Description")
    
    with pytest.raises(ValueError):
        storage.add_todo("   ", "Description")  # Only whitespace
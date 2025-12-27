"""
Additional unit tests for edge cases in the Todo CLI application.
"""

import pytest
from src.todo import Todo
from src.storage import TodoStorage


def test_todo_with_special_characters():
    """Test creating a todo with special characters in title and description."""
    todo = Todo(id=1, title="Test & Special @ Characters!", description="Description with # special $ chars % ^ & *")
    
    assert todo.title == "Test & Special @ Characters!"
    assert todo.description == "Description with # special $ chars % ^ & *"


def test_todo_with_long_title_and_description():
    """Test creating a todo with very long title and description."""
    long_title = "A" * 1000  # 1000 characters
    long_description = "B" * 5000  # 5000 characters
    
    todo = Todo(id=1, title=long_title, description=long_description)
    
    assert todo.title == long_title
    assert todo.description == long_description


def test_storage_get_nonexistent_todo():
    """Test getting a non-existent todo from storage."""
    storage = TodoStorage()
    
    # Try to get a todo with an ID that doesn't exist
    result = storage.get_todo(999)
    
    # Should return None
    assert result is None


def test_storage_update_nonexistent_todo():
    """Test updating a non-existent todo in storage."""
    storage = TodoStorage()
    
    # Try to update a todo with an ID that doesn't exist
    result = storage.update_todo(999, title="New Title")
    
    # Should return None
    assert result is None


def test_storage_update_todo_with_none_values():
    """Test updating a todo with None values for title and description."""
    storage = TodoStorage()
    
    # Add a todo
    original_todo = storage.add_todo("Original Title", "Original Description")
    
    # Update with None values (should not change those fields)
    updated_todo = storage.update_todo(original_todo.id, title=None, description=None)
    
    # Verify no changes were made
    assert updated_todo is not None
    assert updated_todo.title == "Original Title"
    assert updated_todo.description == "Original Description"
    
    # Verify the stored todo also remains unchanged
    stored_todo = storage.get_todo(original_todo.id)
    assert stored_todo.title == "Original Title"
    assert stored_todo.description == "Original Description"


def test_storage_add_todo_with_newline_characters():
    """Test adding a todo with newline characters in title and description."""
    storage = TodoStorage()
    
    # Add a todo with newlines
    new_todo = storage.add_todo("Title\nwith\nnewlines", "Description\nwith\nnewlines")
    
    # Newlines should be preserved but properly handled
    assert new_todo.title == "Title\nwith\nnewlines"
    assert new_todo.description == "Description\nwith\nnewlines"


def test_storage_multiple_operations_sequentially():
    """Test performing multiple storage operations sequentially."""
    storage = TodoStorage()
    
    # Add multiple todos
    todo1 = storage.add_todo("First Todo", "Description 1")
    todo2 = storage.add_todo("Second Todo", "Description 2")
    todo3 = storage.add_todo("Third Todo", "Description 3")
    
    # Update one
    updated_todo = storage.update_todo(todo2.id, title="Updated Second Todo")
    assert updated_todo.title == "Updated Second Todo"
    
    # Mark one as complete
    completed_todo = storage.update_todo_status(todo1.id, True)
    assert completed_todo.completed is True
    
    # Delete one
    delete_result = storage.delete_todo(todo3.id)
    assert delete_result is True
    
    # Verify the state
    all_todos = storage.get_all_todos()
    assert len(all_todos) == 2  # Two remaining after deletion
    
    # Check that the updated and completed todos are as expected
    remaining_ids = [todo.id for todo in all_todos]
    assert todo1.id in remaining_ids
    assert todo2.id in remaining_ids
    assert todo3.id not in remaining_ids  # Should be deleted
    
    # Check statuses
    for todo in all_todos:
        if todo.id == todo1.id:
            assert todo.completed is True  # Should be marked complete
        elif todo.id == todo2.id:
            assert todo.title == "Updated Second Todo"  # Should have updated title
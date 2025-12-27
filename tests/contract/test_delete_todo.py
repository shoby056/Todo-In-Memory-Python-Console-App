"""
Contract tests for the delete todo functionality in the Todo CLI application.
"""

from src.storage import TodoStorage


def test_delete_todo_success():
    """Test successfully deleting a todo."""
    storage = TodoStorage()
    
    # Add a todo
    new_todo = storage.add_todo("Test Todo", "Test Description")
    initial_count = len(storage.get_all_todos())
    
    # Verify the todo exists
    assert storage.get_todo(new_todo.id) is not None
    
    # Delete the todo
    result = storage.delete_todo(new_todo.id)
    
    # Verify the deletion was successful
    assert result is True
    
    # Verify the todo no longer exists
    assert storage.get_todo(new_todo.id) is None
    
    # Verify the count decreased by 1
    final_count = len(storage.get_all_todos())
    assert final_count == initial_count - 1


def test_delete_todo_nonexistent_id():
    """Test deleting a todo with a non-existent ID."""
    storage = TodoStorage()
    
    # Try to delete a todo with an ID that doesn't exist
    result = storage.delete_todo(999)
    
    # Should return False
    assert result is False


def test_delete_todo_multiple_todos():
    """Test deleting one todo among multiple todos."""
    storage = TodoStorage()
    
    # Add multiple todos
    todo1 = storage.add_todo("First Todo", "Description 1")
    todo2 = storage.add_todo("Second Todo", "Description 2")
    todo3 = storage.add_todo("Third Todo", "Description 3")
    
    initial_count = len(storage.get_all_todos())
    assert initial_count == 3
    
    # Delete the second todo
    result = storage.delete_todo(todo2.id)
    
    # Verify the deletion was successful
    assert result is True
    
    # Verify the deleted todo no longer exists
    assert storage.get_todo(todo2.id) is None
    
    # Verify the other todos still exist
    assert storage.get_todo(todo1.id) is not None
    assert storage.get_todo(todo3.id) is not None
    
    # Verify the count decreased by 1
    final_count = len(storage.get_all_todos())
    assert final_count == initial_count - 1


def test_delete_todo_then_add_new():
    """Test that deleting a todo and adding a new one doesn't reuse the ID."""
    storage = TodoStorage()
    
    # Add a todo and get its ID
    original_todo = storage.add_todo("Original Todo", "Description")
    original_id = original_todo.id
    
    # Delete the todo
    storage.delete_todo(original_id)
    
    # Add a new todo
    new_todo = storage.add_todo("New Todo", "New Description")
    
    # The new todo should have a different ID (next in sequence)
    assert new_todo.id == original_id + 1


def test_delete_all_todos():
    """Test deleting all todos."""
    storage = TodoStorage()
    
    # Add multiple todos
    todo1 = storage.add_todo("First Todo", "Description 1")
    todo2 = storage.add_todo("Second Todo", "Description 2")
    todo3 = storage.add_todo("Third Todo", "Description 3")
    
    initial_count = len(storage.get_all_todos())
    assert initial_count == 3
    
    # Delete all todos
    result1 = storage.delete_todo(todo1.id)
    result2 = storage.delete_todo(todo2.id)
    result3 = storage.delete_todo(todo3.id)
    
    # Verify all deletions were successful
    assert result1 is True
    assert result2 is True
    assert result3 is True
    
    # Verify no todos remain
    final_todos = storage.get_all_todos()
    assert len(final_todos) == 0
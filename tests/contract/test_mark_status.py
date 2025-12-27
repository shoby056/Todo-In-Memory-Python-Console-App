"""
Contract tests for the mark complete/incomplete functionality in the Todo CLI application.
"""

from src.storage import TodoStorage


def test_update_todo_status_complete():
    """Test marking a todo as complete."""
    storage = TodoStorage()
    
    # Add a todo
    new_todo = storage.add_todo("Test Todo", "Test Description")
    
    # Verify initial status is incomplete
    assert new_todo.completed is False
    
    # Mark as complete
    updated_todo = storage.update_todo_status(new_todo.id, True)
    
    # Verify the returned todo has updated status
    assert updated_todo is not None
    assert updated_todo.completed is True
    
    # Verify the stored todo also has updated status
    stored_todo = storage.get_todo(new_todo.id)
    assert stored_todo.completed is True


def test_update_todo_status_incomplete():
    """Test marking a todo as incomplete."""
    storage = TodoStorage()
    
    # Add a todo and mark it as complete
    new_todo = storage.add_todo("Test Todo", "Test Description")
    storage.update_todo_status(new_todo.id, True)  # Mark as complete first
    
    # Verify initial status is complete
    stored_todo = storage.get_todo(new_todo.id)
    assert stored_todo.completed is True
    
    # Mark as incomplete
    updated_todo = storage.update_todo_status(new_todo.id, False)
    
    # Verify the returned todo has updated status
    assert updated_todo is not None
    assert updated_todo.completed is False
    
    # Verify the stored todo also has updated status
    stored_todo = storage.get_todo(new_todo.id)
    assert stored_todo.completed is False


def test_update_todo_status_nonexistent_id():
    """Test updating status for a non-existent todo ID."""
    storage = TodoStorage()
    
    # Try to update status for an ID that doesn't exist
    result = storage.update_todo_status(999, True)
    
    # Should return None
    assert result is None


def test_update_todo_status_multiple_todos():
    """Test updating status for multiple todos."""
    storage = TodoStorage()
    
    # Add multiple todos
    todo1 = storage.add_todo("First Todo", "Description 1")
    todo2 = storage.add_todo("Second Todo", "Description 2")
    todo3 = storage.add_todo("Third Todo", "Description 3")
    
    # Mark first as complete, second as incomplete (already is), third as complete
    updated1 = storage.update_todo_status(todo1.id, True)
    updated2 = storage.update_todo_status(todo2.id, False)  # Already incomplete
    updated3 = storage.update_todo_status(todo3.id, True)
    
    # Verify all returns are valid
    assert updated1 is not None
    assert updated2 is not None
    assert updated3 is not None
    
    # Verify statuses are correct
    assert updated1.completed is True
    assert updated2.completed is False
    assert updated3.completed is True
    
    # Verify stored versions are also correct
    stored1 = storage.get_todo(todo1.id)
    stored2 = storage.get_todo(todo2.id)
    stored3 = storage.get_todo(todo3.id)
    
    assert stored1.completed is True
    assert stored2.completed is False
    assert stored3.completed is True
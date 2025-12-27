"""
Contract tests for the update todo functionality in the Todo CLI application.
"""

from src.storage import TodoStorage


def test_update_todo_title():
    """Test updating a todo's title."""
    storage = TodoStorage()
    
    # Add a todo
    original_todo = storage.add_todo("Original Title", "Original Description")
    
    # Update the title
    updated_todo = storage.update_todo(original_todo.id, title="New Title")
    
    # Verify the returned todo has the updated title
    assert updated_todo is not None
    assert updated_todo.title == "New Title"
    assert updated_todo.description == "Original Description"  # Description should remain unchanged
    assert updated_todo.id == original_todo.id  # ID should remain unchanged
    
    # Verify the stored todo also has the updated title
    stored_todo = storage.get_todo(original_todo.id)
    assert stored_todo.title == "New Title"
    assert stored_todo.description == "Original Description"


def test_update_todo_description():
    """Test updating a todo's description."""
    storage = TodoStorage()
    
    # Add a todo
    original_todo = storage.add_todo("Original Title", "Original Description")
    
    # Update the description
    updated_todo = storage.update_todo(original_todo.id, description="New Description")
    
    # Verify the returned todo has the updated description
    assert updated_todo is not None
    assert updated_todo.title == "Original Title"  # Title should remain unchanged
    assert updated_todo.description == "New Description"
    assert updated_todo.id == original_todo.id  # ID should remain unchanged
    
    # Verify the stored todo also has the updated description
    stored_todo = storage.get_todo(original_todo.id)
    assert stored_todo.title == "Original Title"
    assert stored_todo.description == "New Description"


def test_update_todo_both_title_and_description():
    """Test updating both a todo's title and description."""
    storage = TodoStorage()
    
    # Add a todo
    original_todo = storage.add_todo("Original Title", "Original Description")
    
    # Update both title and description
    updated_todo = storage.update_todo(original_todo.id, title="New Title", description="New Description")
    
    # Verify the returned todo has both updated
    assert updated_todo is not None
    assert updated_todo.title == "New Title"
    assert updated_todo.description == "New Description"
    assert updated_todo.id == original_todo.id  # ID should remain unchanged
    
    # Verify the stored todo also has both updated
    stored_todo = storage.get_todo(original_todo.id)
    assert stored_todo.title == "New Title"
    assert stored_todo.description == "New Description"


def test_update_todo_nonexistent_id():
    """Test updating a todo with a non-existent ID."""
    storage = TodoStorage()
    
    # Try to update a todo with an ID that doesn't exist
    result = storage.update_todo(999, title="New Title")
    
    # Should return None
    assert result is None


def test_update_todo_title_validation():
    """Test that updating a todo with an empty title raises ValueError."""
    storage = TodoStorage()
    
    # Add a todo
    original_todo = storage.add_todo("Original Title", "Original Description")
    
    # Try to update with an empty title
    try:
        result = storage.update_todo(original_todo.id, title="")
        # If no exception was raised, the test should fail
        assert False, "Expected ValueError was not raised"
    except ValueError:
        # Expected behavior
        pass
    
    # Also try with whitespace-only title
    try:
        result = storage.update_todo(original_todo.id, title="   ")
        # If no exception was raised, the test should fail
        assert False, "Expected ValueError was not raised for whitespace title"
    except ValueError:
        # Expected behavior
        pass
    
    # Verify the original todo is unchanged
    stored_todo = storage.get_todo(original_todo.id)
    assert stored_todo.title == "Original Title"
    assert stored_todo.description == "Original Description"


def test_update_todo_optional_parameters():
    """Test that updating with None values doesn't change those fields."""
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
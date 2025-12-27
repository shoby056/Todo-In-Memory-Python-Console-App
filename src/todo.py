"""
Todo data model for the Todo CLI application.

This module defines the Todo class which represents a single todo item
with attributes like ID, title, description, and completion status.
"""

class Todo:
    """
    Represents a single todo item.
    
    Attributes:
        id (int): Unique identifier for the todo
        title (str): Brief description of the task (required)
        description (str): Detailed explanation of the task (optional)
        completed (bool): Indicates whether the task is completed (default: False)
    """
    
    def __init__(self, id, title, description="", completed=False):
        """
        Initialize a new Todo instance.
        
        Args:
            id (int): Unique identifier for the todo
            title (str): Brief description of the task
            description (str, optional): Detailed explanation of the task. Defaults to "".
            completed (bool, optional): Completion status. Defaults to False.
        
        Raises:
            ValueError: If title is empty or only whitespace
        """
        if not title or not title.strip():
            raise ValueError("Title cannot be empty or only whitespace")
        
        self.id = id
        self.title = title.strip()
        self.description = description.strip() if description else ""
        self.completed = completed

    def __str__(self):
        """
        String representation of the Todo object.
        
        Returns:
            str: Formatted string representation of the todo
        """
        status = "Complete" if self.completed else "Incomplete"
        return f"ID: {self.id} | Title: {self.title} | Description: {self.description} | Status: {status}"

    def to_dict(self):
        """
        Convert the Todo object to a dictionary representation.
        
        Returns:
            dict: Dictionary representation of the todo with id, title, description, and completed keys
        """
        return {
            "id": self.id,
            "title": self.title,
            "description": self.description,
            "completed": self.completed
        }
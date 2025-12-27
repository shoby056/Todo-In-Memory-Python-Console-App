"""
In-memory storage module for the Todo CLI application.

This module manages the storage and retrieval of todos in memory.
It provides methods to add, get, update, delete, and list todos.
"""

from todo import Todo


class TodoStorage:
    """
    Manages in-memory storage of todos.
    
    This class provides methods to perform CRUD operations on todos,
    as well as generate unique IDs for new todos.
    """
    
    def __init__(self):
        """
        Initialize the storage with an empty collection of todos
        and set the initial next_id to 1.
        """
        self.todos = {}  # Dictionary to store todos with ID as key
        self.next_id = 1  # Counter for generating unique IDs
    
    def add_todo(self, title, description=""):
        """
        Add a new todo to the storage.
        
        Args:
            title (str): The title of the new todo
            description (str, optional): The description of the new todo. Defaults to "".
        
        Returns:
            Todo: The newly created Todo object
        """
        # Create a new Todo with a unique ID
        new_todo = Todo(id=self.next_id, title=title, description=description, completed=False)
        
        # Store the new todo in the dictionary
        self.todos[new_todo.id] = new_todo
        
        # Increment the next_id for the next todo
        self.next_id += 1
        
        return new_todo
    
    def get_todo(self, todo_id):
        """
        Retrieve a specific todo by its ID.
        
        Args:
            todo_id (int): The ID of the todo to retrieve
        
        Returns:
            Todo: The todo with the specified ID, or None if not found
        """
        return self.todos.get(todo_id)
    
    def get_all_todos(self):
        """
        Retrieve all todos from storage.
        
        Returns:
            list: A list of all Todo objects in storage
        """
        return list(self.todos.values())
    
    def update_todo(self, todo_id, title=None, description=None):
        """
        Update an existing todo's title and/or description.
        
        Args:
            todo_id (int): The ID of the todo to update
            title (str, optional): The new title for the todo. Defaults to None.
            description (str, optional): The new description for the todo. Defaults to None.
        
        Returns:
            Todo: The updated Todo object, or None if the todo doesn't exist
        """
        if todo_id not in self.todos:
            return None
        
        todo = self.todos[todo_id]
        
        # Update title if provided
        if title is not None:
            if not title or not title.strip():
                raise ValueError("Title cannot be empty or only whitespace")
            todo.title = title.strip()
        
        # Update description if provided
        if description is not None:
            todo.description = description.strip() if description else ""
        
        return todo
    
    def update_todo_status(self, todo_id, completed):
        """
        Update the completion status of a todo.
        
        Args:
            todo_id (int): The ID of the todo to update
            completed (bool): The new completion status
        
        Returns:
            Todo: The updated Todo object, or None if the todo doesn't exist
        """
        if todo_id not in self.todos:
            return None
        
        todo = self.todos[todo_id]
        todo.completed = completed
        return todo
    
    def delete_todo(self, todo_id):
        """
        Delete a todo by its ID.
        
        Args:
            todo_id (int): The ID of the todo to delete
        
        Returns:
            bool: True if the todo was deleted, False if it didn't exist
        """
        if todo_id not in self.todos:
            return False
        
        del self.todos[todo_id]
        return True
    
    def get_next_id(self):
        """
        Get the next available ID for a new todo.
        
        Returns:
            int: The next available ID
        """
        return self.next_id
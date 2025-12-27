"""
CLI interface module for the Todo CLI application.

This module handles user input/output and menu navigation.
"""

from storage import TodoStorage


class TodoCLI:
    """
    Handles all user interaction through console input/output.
    
    This class displays menus, gets user input, validates commands,
    and shows results to the user.
    """
    
    def __init__(self, storage):
        """
        Initialize the CLI interface with a storage instance.
        
        Args:
            storage (TodoStorage): The storage instance to use for todo operations
        """
        self.storage = storage
    
    def display_menu(self):
        """
        Display the main menu options to the user.
        """
        print("\n" + "="*40)
        print("Welcome to the Todo App!")
        print("="*40)
        print("1. Add Todo")
        print("2. View Todos")
        print("3. Update Todo")
        print("4. Delete Todo")
        print("5. Mark Complete/Incomplete")
        print("6. Exit")
        print("-"*40)
    
    def get_user_choice(self):
        """
        Get the user's menu choice.
        
        Returns:
            str: The user's menu choice
        """
        return input("Choose an option: ").strip()
    
    def add_todo(self):
        """
        Handle the add todo functionality.
        """
        print("\n--- Add New Todo ---")
        title = input("Enter title: ").strip()
        
        # Validate that title is not empty
        if not title:
            print("Error: Title is required")
            return
        
        description = input("Enter description (optional): ").strip()
        
        try:
            new_todo = self.storage.add_todo(title, description)
            print(f"Todo added with ID: {new_todo.id}")
        except ValueError as e:
            print(f"Error: {e}")
    
    def view_todos(self):
        """
        Handle the view todos functionality.
        """
        print("\n--- View Todos ---")
        todos = self.storage.get_all_todos()
        
        if not todos:
            print("No todos found")
            return
        
        for todo in todos:
            status = "Complete" if todo.completed else "Incomplete"
            print(f"ID: {todo.id} | Title: {todo.title} | Description: {todo.description} | Status: {status}")
    
    def update_todo(self):
        """
        Handle the update todo functionality.
        """
        print("\n--- Update Todo ---")
        
        try:
            todo_id = int(input("Enter todo ID to update: ").strip())
        except ValueError:
            print("Error: Invalid ID format. Please enter a number.")
            return
        
        # Check if the todo exists
        existing_todo = self.storage.get_todo(todo_id)
        if not existing_todo:
            print(f"Error: Todo with ID {todo_id} not found")
            return
        
        # Get new title (or keep current if empty input)
        new_title_input = input(f"Enter new title (current: '{existing_todo.title}', press Enter to keep current): ").strip()
        new_title = new_title_input if new_title_input else existing_todo.title
        
        # Get new description (or keep current if empty input)
        new_description_input = input(f"Enter new description (current: '{existing_todo.description}', press Enter to keep current): ").strip()
        new_description = new_description_input if new_description_input else existing_todo.description
        
        try:
            updated_todo = self.storage.update_todo(todo_id, new_title, new_description)
            if updated_todo:
                print("Todo updated successfully")
            else:
                print(f"Error: Todo with ID {todo_id} not found")
        except ValueError as e:
            print(f"Error: {e}")
    
    def delete_todo(self):
        """
        Handle the delete todo functionality.
        """
        print("\n--- Delete Todo ---")
        
        try:
            todo_id = int(input("Enter todo ID to delete: ").strip())
        except ValueError:
            print("Error: Invalid ID format. Please enter a number.")
            return
        
        # Confirm deletion
        confirmation = input(f"Are you sure you want to delete todo with ID {todo_id}? (y/N): ").strip().lower()
        if confirmation not in ['y', 'yes']:
            print("Deletion cancelled")
            return
        
        # Attempt deletion
        if self.storage.delete_todo(todo_id):
            print("Todo deleted successfully")
        else:
            print(f"Error: Todo with ID {todo_id} not found")
    
    def mark_complete_incomplete(self):
        """
        Handle the mark complete/incomplete functionality.
        """
        print("\n--- Mark Complete/Incomplete ---")
        
        try:
            todo_id = int(input("Enter todo ID: ").strip())
        except ValueError:
            print("Error: Invalid ID format. Please enter a number.")
            return
        
        # Check if the todo exists
        existing_todo = self.storage.get_todo(todo_id)
        if not existing_todo:
            print(f"Error: Todo with ID {todo_id} not found")
            return
        
        # Get status choice
        status_choice = input(f"Mark as (C)omplete or (I)ncomplete? Current: {'Complete' if existing_todo.completed else 'Incomplete'}: ").strip().upper()
        
        if status_choice == 'C':
            new_status = True
        elif status_choice == 'I':
            new_status = False
        else:
            print("Error: Invalid choice. Please enter 'C' for complete or 'I' for incomplete.")
            return
        
        # Update status
        updated_todo = self.storage.update_todo_status(todo_id, new_status)
        if updated_todo:
            status_text = "Complete" if new_status else "Incomplete"
            print(f"Todo marked as {status_text}")
        else:
            print(f"Error: Todo with ID {todo_id} not found")
    
    def run(self):
        """
        Run the main CLI loop.
        """
        while True:
            self.display_menu()
            choice = self.get_user_choice()
            
            if choice == '1':
                self.add_todo()
            elif choice == '2':
                self.view_todos()
            elif choice == '3':
                self.update_todo()
            elif choice == '4':
                self.delete_todo()
            elif choice == '5':
                self.mark_complete_incomplete()
            elif choice == '6':
                print("Goodbye!")
                break
            else:
                print("Error: Invalid option. Please choose a number from the menu.")
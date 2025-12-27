# Quickstart Guide: The Evolution of Todo – In-Memory Python Console Application

**Date**: 2025-12-27  
**Feature**: 001-todo-cli-app

## Overview
This guide provides instructions for running and using the console-based Todo application.

## Prerequisites
- Python 3.13+ installed on your system

## Running the Application
1. Navigate to the project root directory
2. Run the command: `python src/main.py`
3. The application will start and display the main menu

## Using the Application
Once the application starts, you will see a menu with the following options:

1. **Add Todo**: Creates a new todo item
   - Enter title when prompted
   - Optionally enter description when prompted
   - The todo will be created with a unique ID and marked as incomplete

2. **View Todos**: Displays all existing todo items
   - Shows ID, title, description, and completion status for each todo
   - If no todos exist, a message will indicate this

3. **Update Todo**: Modifies an existing todo's title or description
   - Enter the ID of the todo you want to update
   - Enter the new title (or press Enter to keep current title)
   - Enter the new description (or press Enter to keep current description)

4. **Delete Todo**: Removes a todo item
   - Enter the ID of the todo you want to delete
   - Confirm deletion if prompted

5. **Mark Complete/Incomplete**: Changes the completion status of a todo
   - Enter the ID of the todo you want to update
   - Select whether to mark it as complete or incomplete

6. **Exit**: Exits the application

## Error Handling
- If you enter an invalid menu option, the application will prompt you again
- If you enter a non-existent todo ID, you'll receive an error message
- If you try to add a todo without a title, you'll be prompted to enter one

## Example Usage
```
Welcome to the Todo App!
1. Add Todo
2. View Todos
3. Update Todo
4. Delete Todo
5. Mark Complete/Incomplete
6. Exit
Choose an option: 1
Enter title: Buy groceries
Enter description: Milk, eggs, bread
Todo added with ID: 1

Choose an option: 2
ID: 1 | Title: Buy groceries | Description: Milk, eggs, bread | Status: Incomplete

Choose an option: 5
Enter todo ID: 1
Mark as (C)omplete or (I)ncomplete: C
Todo marked as complete
```

## Development
To modify the application:
1. The main application flow is in `src/main.py`
2. The Todo data model is defined in `src/todo.py`
3. Storage operations are handled in `src/storage.py`
4. CLI interactions are managed in `src/cli.py`
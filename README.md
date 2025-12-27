# Todo CLI Application

A console-based, in-memory Todo application built with Python.

## Features

- Add new todos with title and description
- View all todos with status indicators
- Update existing todos
- Delete todos by ID
- Mark todos as complete/incomplete

## Requirements

- Python 3.13+

## Installation

1. Clone the repository
2. Navigate to the project directory
3. Run the application with `python src/main.py`

## Usage

Run the application:

```bash
python src/main.py
```

The application will present a menu with the following options:
1. Add Todo - Create a new todo item
2. View Todos - Display all existing todo items
3. Update Todo - Modify an existing todo's title or description
4. Delete Todo - Remove a todo by its ID
5. Mark Complete/Incomplete - Change a todo's completion status
6. Exit - Quit the application

## Project Structure

```
src/
├── main.py              # Application entry point
├── todo.py              # Todo data model
├── storage.py           # In-memory storage handling
└── cli.py               # CLI interaction and menu logic

tests/
├── unit/
│   ├── test_todo.py
│   ├── test_edge_cases.py
│   └── test_storage.py
├── integration/
│   └── test_app_flow.py
└── contract/
    ├── test_add_todo.py
    ├── test_view_todos.py
    ├── test_mark_status.py
    ├── test_update_todo.py
    └── test_delete_todo.py
```

## Testing

To run the tests, you can use pytest:

```bash
pip install pytest
pytest tests/
```

## Architecture

The application follows a modular architecture with clear separation of concerns:

- **Data Layer**: The `todo.py` module defines the Todo data model
- **Storage Layer**: The `storage.py` module handles in-memory storage of todos
- **Presentation Layer**: The `cli.py` module handles user interaction
- **Application Layer**: The `main.py` module coordinates the application flow
# Data Model: The Evolution of Todo – In-Memory Python Console Application

**Date**: 2025-12-27  
**Feature**: 001-todo-cli-app  
**Input**: Feature specification from `/specs/001-todo-cli-app/spec.md`

## Overview
This document defines the data model for the Todo application, including entities, attributes, relationships, and validation rules.

## Todo Entity

### Attributes
- **id** (integer, required, unique)
  - Purpose: Unique identifier for the todo
  - Constraints: Must be unique across all todos, auto-generated
  - Validation: Positive integer

- **title** (string, required)
  - Purpose: Brief description of the task
  - Constraints: Required field, non-empty
  - Validation: Must not be empty or only whitespace

- **description** (string, optional)
  - Purpose: Detailed explanation of the task
  - Constraints: Optional field, may be empty
  - Validation: No specific constraints (can be empty)

- **completed** (boolean, required)
  - Purpose: Indicates whether the task is completed
  - Constraints: Required field
  - Validation: Must be either True or False, defaults to False

### State Transitions
- **New Todo**: Created with `completed = False`
- **Mark Complete**: Transition from `completed = False` to `completed = True`
- **Mark Incomplete**: Transition from `completed = True` to `completed = False`

### Relationships
- The Todo entity is self-contained and does not have relationships with other entities in this implementation

## Storage Model

### In-Memory Storage Structure
- **todos** (dictionary)
  - Key: todo.id (integer)
  - Value: todo object (Todo instance)
  - Purpose: Provides O(1) access to todos by ID

- **next_id** (integer)
  - Purpose: Tracks the next available ID for new todos
  - Initial value: 1
  - Increment: Increases by 1 each time a new todo is created

## Validation Rules
1. **Title Required**: Every todo must have a title that is not empty or only whitespace
2. **ID Uniqueness**: Each todo must have a unique ID
3. **Boolean Status**: The completed field must be a boolean value (True/False)
4. **ID Existence**: Operations that reference a todo ID must verify the ID exists before proceeding

## Constraints
1. **In-Memory Only**: All data is stored in memory and will be lost when the application terminates
2. **Single User**: The application is designed for a single user session
3. **No Duplicate IDs**: The system must ensure no duplicate IDs are created
4. **Beginner-Friendly**: Error messages and data validation should be clear and helpful to beginners
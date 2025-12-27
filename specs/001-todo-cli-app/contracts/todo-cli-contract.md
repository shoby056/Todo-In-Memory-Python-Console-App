# API Contract: The Evolution of Todo – In-Memory Python Console Application

**Date**: 2025-12-27  
**Feature**: 001-todo-cli-app

## Overview
This document describes the CLI interface contracts for the Todo application. Since this is a console application, the "API" consists of user commands and system responses.

## Command Interface

### 1. Add Todo Command
**Command Input**: User selects option 1 from main menu, then provides title and description
**Request Format**:
- Menu selection: integer (1)
- Title input: string (required, non-empty)
- Description input: string (optional)

**Response Format**:
- Success: "Todo added with ID: {id}"
- Error: "Error: Title is required" (if title is empty)

**Validation Rules**:
- Title must not be empty or only whitespace
- Description can be empty

### 2. View Todos Command
**Command Input**: User selects option 2 from main menu
**Request Format**:
- Menu selection: integer (2)

**Response Format**:
- Success: List of todos in format "ID: {id} | Title: {title} | Description: {description} | Status: {status}"
- Empty: "No todos found"

### 3. Update Todo Command
**Command Input**: User selects option 3 from main menu, then provides todo ID and new values
**Request Format**:
- Menu selection: integer (3)
- ID input: integer (must exist in storage)
- New title: string (optional, empty means no change)
- New description: string (optional, empty means no change)

**Response Format**:
- Success: "Todo updated successfully"
- Error: "Error: Todo with ID {id} not found"

**Validation Rules**:
- ID must exist in storage
- Title must not be empty if provided

### 4. Delete Todo Command
**Command Input**: User selects option 4 from main menu, then provides todo ID
**Request Format**:
- Menu selection: integer (4)
- ID input: integer (must exist in storage)

**Response Format**:
- Success: "Todo deleted successfully"
- Error: "Error: Todo with ID {id} not found"

**Validation Rules**:
- ID must exist in storage

### 5. Mark Complete/Incomplete Command
**Command Input**: User selects option 5 from main menu, then provides todo ID and status
**Request Format**:
- Menu selection: integer (5)
- ID input: integer (must exist in storage)
- Status input: string ("C" for complete, "I" for incomplete)

**Response Format**:
- Success: "Todo marked as {status}"
- Error: "Error: Todo with ID {id} not found"

**Validation Rules**:
- ID must exist in storage
- Status must be "C" or "I"

### 6. Exit Command
**Command Input**: User selects option 6 from main menu
**Request Format**:
- Menu selection: integer (6)

**Response Format**:
- Success: "Goodbye!" and application exits

## Data Contracts

### Todo Object
```
{
  "id": integer,
  "title": string,
  "description": string,
  "completed": boolean
}
```

**Field Definitions**:
- id: Unique identifier for the todo (positive integer)
- title: Brief description of the task (required, non-empty string)
- description: Detailed explanation of the task (optional string)
- completed: Boolean indicating completion status (boolean, default false)

## Error Response Format
All error responses follow the format:
```
"Error: {descriptive message}"
```

## State Management
- All todos are stored in memory during the application session
- Data is lost when the application terminates
- IDs are assigned sequentially starting from 1
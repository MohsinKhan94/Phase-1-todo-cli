# Todo CLI Application - Phase 1

This is a command-line Todo application built as part of Hackathon II. Phase-1 focuses on building a single-user, in-memory command-line application to demonstrate clean architecture and spec-driven development.

## Important Note about Phase-1

**Phase-1 uses in-memory storage only**, which means tasks do not persist between different command executions. Each command runs in isolation with a fresh memory space. This is intentional for this phase to demonstrate architecture patterns without persistence complexity.

## Features

- Add Task: `todo add <title> [description]`
- View Tasks: `todo list`
- Update Task: `todo update <id> <title> [description]`
- Delete Task: `todo delete <id>`
- Mark Task Complete: `todo complete <id>`

## Running the Application

To run the application:

```bash
python src/main.py [command] [arguments]
```

### Examples:

Add a task:
```bash
python src/main.py add "Buy groceries" "Milk, bread, eggs"
```

List all tasks:
```bash
python src/main.py list
```

Update a task:
```bash
python src/main.py update 1 "Buy food" "Milk, bread, eggs, fruits"
```

Delete a task:
```bash
python src/main.py delete 1
```

Mark a task as complete:
```bash
python src/main.py complete 1
```

## Testing All Functionality

To see all functionality working together in a single execution (recommended), run:

```bash
python test_todo.py
```

This demonstrates all operations in one execution where the in-memory store persists throughout the test.

## Architecture

This application follows clean architecture principles:

- **CLI Layer**: Handles user input/output only (`src/cli/`)
- **Application Services**: Handles business logic (`src/services/`)
- **Domain Models**: Represents core entities (`src/models/`)
- **Storage**: Abstracted behind an in-memory repository

## Constraints

- Data is stored in memory only (no files, no database)
- Single-user application
- No network, web, or API components
- All code generated via AI using specifications
- Persistence will be introduced in Phase-2 without breaking core logic
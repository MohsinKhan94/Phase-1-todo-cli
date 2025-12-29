# Feature: Add Task

## User Story
As a user, I want to add a new task so that I can track things I need to do.

## Command
todo add <title> [description]

## Acceptance Criteria
- A task MUST be created with a unique ID.
- Title MUST be non-empty.
- Description is optional.
- Newly created tasks MUST be marked as incomplete by default.
- The system MUST confirm task creation to the user.

## Error Cases
- If title is missing or empty, return an error message.

## Output Example
Task added successfully.
ID: 1
Title: Buy groceries
Status: Incomplete
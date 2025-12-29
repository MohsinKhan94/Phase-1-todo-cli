# Feature: Update Task

## User Story
As a user, I want to update an existing task so I can change its details.

## Command
todo update <id> <new_title> [new_description]

## Acceptance Criteria
- Task title and/or description MUST be updated.
- Task ID MUST exist.
- Updated task MUST be confirmed to the user.

## Error Cases
- If task ID does not exist, return an error.
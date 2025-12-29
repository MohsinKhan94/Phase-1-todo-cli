# Feature: Delete Task

## User Story
As a user, I want to delete a task so that I can remove tasks I no longer need.

## Command
todo delete <id>

## Acceptance Criteria
- Task MUST be removed from the list.
- User MUST receive confirmation.

## Error Cases
- If task ID does not exist, return an error.
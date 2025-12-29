# Feature: Mark Task Complete

## User Story
As a user, I want to mark tasks as complete or incomplete.

## Command
todo complete <id>

## Acceptance Criteria
- Task completion status MUST toggle.
- Updated status MUST be shown to the user.

## Error Cases
- If task ID does not exist, return an error.
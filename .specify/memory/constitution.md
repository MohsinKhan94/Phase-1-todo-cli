<!--
Sync Impact Report:
- Version change: N/A → 1.0.0 (initial version)
- Added sections: All principles and sections as specified for Todo CLI – Phase 1
- Removed sections: None
- Templates requiring updates:
  - ✅ plan-template.md - Constitution Check section aligns with new principles
  - ✅ spec-template.md - Requirements section aligns with new principles
  - ✅ tasks-template.md - Task categorization reflects new principles
- Follow-up TODOs:
  - [RATIFICATION_DATE]: Needs actual original adoption date (currently using placeholder)
-->

# Todo CLI – Phase 1 Constitution

## Core Principles

### CLI-First Interface
The application MUST run as a command-line interface (CLI); Text in/out protocol: stdin/args → stdout, errors → stderr; Support human-readable formats

### In-Memory Storage
Data MUST be stored in memory only (no files, no database); Single-user application; No network, web, or API components allowed in Phase-1

### Spec-Driven Development (NON-NEGOTIABLE)
Code MUST be generated via AI using specifications; No manual coding is allowed outside AI-generated output; Specifications drive all implementation

### Deterministic Operations
All operations MUST be deterministic; Invalid operations MUST return a clear error message; Task IDs MUST never be reused within a single program execution

### Clean Architecture
System MUST follow separation of concerns: CLI layer handles user input/output only, Application services handle business logic, Domain models represent core entities, Storage is abstracted behind an in-memory repository

### Domain Integrity
A Task represents a single todo item; Each Task MUST have a unique integer ID (auto-incremented), a title (required, non-empty), an optional description, and a completion status (complete or incomplete)

## Additional Constraints

No business logic is allowed in the CLI layer; Tasks exist only for the duration of the program runtime; Persistence, authentication, AI, databases, and cloud deployment are explicitly forbidden in Phase-1

## Output Standards

CLI output MUST be human-readable; Lists MUST clearly indicate Task ID, Task title, and Completion status; Errors MUST be descriptive and user-friendly

## Governance

This constitution governs all development practices for Phase-1; Amendments require documentation and approval; All implementations must comply with these principles

**Version**: 1.0.0 | **Ratified**: 2025-01-01 | **Last Amended**: 2025-12-29

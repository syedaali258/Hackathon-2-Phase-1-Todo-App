<!-- SYNC IMPACT REPORT
Version change: N/A (initial creation) → 1.0.0
List of modified principles: N/A (initial creation)
Added sections: All principles and sections from user input
Removed sections: None
Templates requiring updates:
- .specify/templates/plan-template.md ✅ updated
- .specify/templates/spec-template.md ✅ updated
- .specify/templates/tasks-template.md ✅ updated
- .specify/templates/commands/*.md ⚠ pending
Follow-up TODOs: None
-->
# Todo App Constitution

## Core Principles

### Spec-Driven Development Only
All development must follow spec-driven development practices; No code is written without prior specification; Specifications must be complete and approved before implementation begins.

### No Manual Coding by Humans
All code must be generated via Claude Code; Human developers may not manually write code; All code changes must go through AI-assisted generation process.

### Clean, Readable Python Code
Code must be clean, readable, and maintainable; Python 3.13+ standards must be followed; Code should be self-documenting with clear variable names.

### Simple Console-Based UX
User interface must be simple console-based; No GUI components allowed; Focus on clean command-line interactions and clear output.

### In-Memory Data Storage Only
All data must be stored in memory only; No file persistence allowed; No external databases or storage systems permitted.

## Constraints

### Python 3.13+ Required
All code must be compatible with Python 3.13+; No older Python versions supported; Leverage latest Python features appropriately.

### No External Databases
No external database systems allowed; All data must remain in application memory; No integration with SQL or NoSQL databases.

### No File Persistence
No file-based storage allowed; Data is ephemeral and lost on application shutdown; No serialization to disk permitted.

### No Frameworks
No external frameworks allowed; Only standard library Python allowed; No third-party dependencies beyond standard library.

## Quality Rules

### Small, Single-Purpose Functions
Functions must be small and serve a single purpose; Each function should have one responsibility; Complex operations should be broken into smaller functions.

### Clear Naming Conventions
Variable and function names must be clear and descriptive; Follow Python naming conventions; Names should clearly indicate purpose and usage.

### Type Hints Where Appropriate
Type hints must be used where appropriate; Function parameters and return values should be typed; Improve code readability and maintainability.

### Simple Error Handling
Error handling must be simple and effective; Handle errors gracefully without complex logic; Provide clear error messages to users.

## Governance

This constitution governs all development practices for the Todo App project. All code changes must comply with these principles. Amendments to this constitution require explicit approval and documentation of the changes and their rationale.

**Version**: 1.0.0 | **Ratified**: 2026-01-04 | **Last Amended**: 2026-01-04
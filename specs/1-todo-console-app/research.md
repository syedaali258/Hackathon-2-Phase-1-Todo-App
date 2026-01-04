# Research: Todo Console App

## Decision: Python Console Application Architecture
**Rationale**: Based on the feature specification and constitution requirements, the application will follow a clean architecture pattern with separation of concerns. The application will have three main layers: models (data), services (business logic), and CLI (user interface). This aligns with the constitution's requirements for small, single-purpose functions and clear separation of concerns.

**Alternatives considered**:
- Single-file script approach (rejected for maintainability)
- Framework-based approach (rejected due to constitution's no-frameworks rule)

## Decision: In-Memory Task Storage
**Rationale**: The constitution explicitly requires in-memory data storage only with no file persistence. We'll implement a simple list-based storage system that maintains task objects in memory during the application lifecycle.

**Alternatives considered**:
- File-based storage (rejected due to constitution requirements)
- Database storage (rejected due to constitution requirements)

## Decision: Menu-Driven Console Interface
**Rationale**: The feature specification requires a console-based UI with simple menu-driven interaction. We'll implement a numbered menu system that allows users to select operations through numeric input.

**Alternatives considered**:
- Command-line arguments only (rejected for usability)
- Full-screen UI libraries (rejected due to no-frameworks constraint)

## Decision: Task ID Auto-Increment
**Rationale**: The specification requires auto-incremented integer IDs. We'll implement a simple counter that increments with each new task and ensures unique IDs.

**Alternatives considered**:
- UUID-based IDs (rejected for simplicity)
- Random number IDs (rejected for potential collisions and non-sequential nature)

## Decision: Python Standard Library Only
**Rationale**: The constitution explicitly prohibits external frameworks and requires Python 3.13+. We'll use only standard library modules like `dataclasses` for models, `typing` for type hints, and basic I/O operations.

**Alternatives considered**:
- External frameworks like Click, Typer (rejected due to constitution)
- Third-party libraries for CLI (rejected due to constitution)
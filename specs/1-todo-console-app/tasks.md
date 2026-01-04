# Implementation Tasks: Todo Console App

**Feature**: Todo Console App
**Input**: Feature specification from spec.md, implementation plan from plan.md, data model from data-model.md, contracts from contracts/

## Phase 1: Project Setup

### Goal
Set up the basic project structure following the implementation plan.

### Independent Test Criteria
- Project directory structure exists as specified
- Basic Python package can be imported
- Entry point script runs without errors

### Implementation Tasks

- [x] T001 Create project directory structure per plan.md: `src/todo_app/`, `src/todo_app/models/`, `src/todo_app/services/`, `src/todo_app/cli/`, `tests/`, `tests/unit/`, `tests/integration/`
- [x] T002 Create all `__init__.py` files in directories: `src/todo_app/__init__.py`, `src/todo_app/models/__init__.py`, `src/todo_app/services/__init__.py`, `src/todo_app/cli/__init__.py`, `tests/__init__.py`, `tests/unit/__init__.py`, `tests/integration/__init__.py`
- [x] T003 Create run.py entry point file in root directory
- [x] T004 Create main.py application entry point in src/todo_app/main.py

## Phase 2: Foundational Components

### Goal
Implement core data models and service layer that will support all user stories.

### Independent Test Criteria
- Task model can be instantiated with required attributes
- TaskService can perform basic operations on tasks
- All validation rules are enforced

### Implementation Tasks

- [x] T005 [P] [US1] Create Task model in src/todo_app/models/task.py with id, title, description, completed attributes and proper validation
- [x] T006 [P] [US1] Create TaskService in src/todo_app/services/task_service.py with in-memory storage implementation
- [x] T007 [P] [US1] Implement add_task method in TaskService with auto-increment ID logic
- [x] T008 [P] [US1] Implement validation for title (1-500 chars) in Task model
- [x] T009 [P] [US2] Implement get_all_tasks method in TaskService
- [x] T010 [P] [US2] Implement get_task_by_id method in TaskService
- [x] T011 [P] [US3] Implement update_task method in TaskService
- [x] T012 [P] [US4] Implement delete_task method in TaskService
- [x] T013 [P] [US5] Implement toggle_completion method in TaskService
- [x] T014 [P] Add type hints to all methods and classes according to constitution

## Phase 3: User Story 1 - Add New Tasks (Priority: P1)

### Goal
Enable users to add new tasks with title and description, with unique auto-incremented IDs.

### Independent Test Criteria
- User can add a task with title and description via console
- Task is created with unique auto-incremented ID
- Task status defaults to "Pending"
- Error message shown for invalid input (empty title)

### Implementation Tasks

- [x] T015 [P] [US1] Create menu function for adding tasks in src/todo_app/cli/menu.py
- [x] T016 [P] [US1] Implement input validation for add task functionality
- [x] T017 [P] [US1] Connect add task menu to TaskService add_task method
- [x] T018 [P] [US1] Add error handling for empty title validation
- [x] T019 [US1] Integrate add task functionality with main application flow

## Phase 4: User Story 2 - View All Tasks (Priority: P1)

### Goal
Allow users to see all tasks with ID, title, and completion status.

### Independent Test Criteria
- User can view all tasks via console
- All tasks displayed with ID, title, and completion status
- Appropriate message shown when no tasks exist

### Implementation Tasks

- [x] T020 [P] [US2] Create menu function for viewing tasks in src/todo_app/cli/menu.py
- [x] T021 [P] [US2] Implement display logic for task list with ID, title, and status
- [x] T022 [P] [US2] Handle case where no tasks exist in the system
- [x] T023 [P] [US2] Connect view tasks menu to TaskService get_all_tasks method
- [x] T024 [US2] Integrate view tasks functionality with main application flow

## Phase 5: User Story 3 - Update Task Details (Priority: P2)

### Goal
Allow users to modify title and description of existing tasks using task ID.

### Independent Test Criteria
- User can update task details via console using task ID
- Task details are updated successfully when valid ID provided
- Error message shown for invalid task ID

### Implementation Tasks

- [x] T025 [P] [US3] Create menu function for updating tasks in src/todo_app/cli/menu.py
- [x] T026 [P] [US3] Implement input validation for update task functionality
- [x] T027 [P] [US3] Connect update task menu to TaskService update_task method
- [x] T028 [P] [US3] Add error handling for invalid task ID
- [x] T029 [US3] Integrate update task functionality with main application flow

## Phase 6: User Story 4 - Delete Tasks (Priority: P2)

### Goal
Allow users to remove tasks from the system using task ID.

### Independent Test Criteria
- User can delete a task via console using task ID
- Task is removed from system when valid ID provided
- Error message shown for invalid task ID

### Implementation Tasks

- [x] T030 [P] [US4] Create menu function for deleting tasks in src/todo_app/cli/menu.py
- [x] T031 [P] [US4] Implement confirmation logic for delete operation
- [x] T032 [P] [US4] Connect delete task menu to TaskService delete_task method
- [x] T033 [P] [US4] Add error handling for invalid task ID
- [x] T034 [US4] Integrate delete task functionality with main application flow

## Phase 7: User Story 5 - Toggle Task Completion Status (Priority: P2)

### Goal
Allow users to mark tasks as complete or incomplete using task ID.

### Independent Test Criteria
- User can toggle task completion status via console using task ID
- Task status changes correctly (Pending ↔ Completed)
- Error message shown for invalid task ID

### Implementation Tasks

- [x] T035 [P] [US5] Create menu function for toggling task completion in src/todo_app/cli/menu.py
- [x] T036 [P] [US5] Connect toggle completion menu to TaskService toggle_completion method
- [x] T037 [P] [US5] Add error handling for invalid task ID
- [x] T038 [US5] Integrate toggle completion functionality with main application flow

## Phase 8: Menu Integration & Main Application Flow

### Goal
Integrate all user stories into a cohesive menu-driven console interface.

### Independent Test Criteria
- Main menu presents all available options clearly
- Each menu option routes to appropriate functionality
- Application flows smoothly between operations

### Implementation Tasks

- [x] T039 [P] Create main menu interface in src/todo_app/cli/menu.py with options 1-6
- [x] T040 [P] Implement menu navigation logic with loop until exit option selected
- [x] T041 [P] Add error handling for invalid menu selections
- [x] T042 [P] Integrate all user story functionalities into main menu
- [x] T043 [P] Implement main application loop in src/todo_app/main.py
- [x] T044 Complete main function to start the application

## Phase 9: Polish & Cross-Cutting Concerns

### Goal
Add finishing touches, error handling, and ensure all constitution requirements are met.

### Independent Test Criteria
- All user stories work independently and together
- Error messages are clear and user-friendly
- Application follows all constitution requirements

### Implementation Tasks

- [x] T045 [P] Add comprehensive error handling throughout the application
- [x] T046 [P] Improve user experience with clear prompts and messages
- [x] T047 [P] Ensure all functions follow single-responsibility principle per constitution
- [x] T048 [P] Verify all code uses only standard library per constitution
- [x] T049 [P] Add docstrings to all functions and classes
- [x] T050 [P] Ensure all type hints are properly applied
- [x] T051 [P] Test application with multiple tasks to verify performance
- [x] T052 Complete final integration testing of all features

## Dependencies

User stories can be developed independently after foundational components are in place. The foundational components (Phase 2) must be completed before any user story implementation can begin.

## Parallel Execution Examples

- Tasks T005-T008 can be developed in parallel as they're all part of the Task model and service setup
- Tasks T015-T019 (Add Task), T020-T024 (View Tasks), T025-T029 (Update Task), T030-T034 (Delete Task), T035-T037 (Toggle Completion) can be developed in parallel after foundational components are complete

## Implementation Strategy

MVP scope includes User Story 1 (Add Tasks) and User Story 2 (View Tasks) with basic menu interface. Additional stories can be implemented incrementally after MVP is functional.
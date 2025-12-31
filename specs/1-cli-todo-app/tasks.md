---
description: "Task list for Command-Line Todo Application implementation"
---

# Tasks: Command-Line Todo Application

**Input**: Design documents from `/specs/1-cli-todo-app/`
**Prerequisites**: plan.md (required), spec.md (required for user stories), research.md, data-model.md, contracts/

**Tests**: No automated tests requested - manual CLI validation per constitution

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3)
- Include exact file paths in descriptions

## Path Conventions

- **Single project**: `src/`, `tests/` at repository root
- **Web app**: `backend/src/`, `frontend/src/`
- **Mobile**: `api/src/`, `ios/src/` or `android/src/`
- Paths shown below assume single project - adjust based on plan.md structure

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure

- [ ] T001 Create project structure per implementation plan in src/, todo_app.py
- [X] T002 [P] Create src/models/ directory for task model
- [X] T003 [P] Create src/services/ directory for todo service
- [X] T004 [P] Create src/cli/ directory for main CLI interface

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

- [X] T005 Create Task model in src/models/task.py with id, title, completed fields
- [X] T006 Create TodoService class in src/services/todo_service.py with in-memory storage
- [X] T007 Create CLI argument parser in src/cli/main.py with subcommands structure
- [X] T008 Implement main application entry point in todo_app.py
- [X] T009 Add error handling utilities in src/lib/utils.py for validation

**Checkpoint**: Foundation ready - user story implementation can now begin in parallel

---

## Phase 3: User Story 1 - Add New Todo Task (Priority: P1) 🎯 MVP

**Goal**: User can add new tasks to the todo list via command line with unique identifier

**Independent Test**: Run `python todo_app.py add "Test task"` and verify task appears in list with unique ID and incomplete status

### Implementation for User Story 1

- [X] T010 [P] [US1] Implement add_task method in src/services/todo_service.py
- [X] T011 [P] [US1] Implement add command handler in src/cli/main.py
- [X] T012 [US1] Add input validation for empty titles in src/lib/utils.py
- [X] T013 [US1] Test add functionality manually by running: `python todo_app.py add "Test task"`

**Checkpoint**: At this point, User Story 1 should be fully functional and testable independently

---

## Phase 4: User Story 2 - View All Todo Tasks (Priority: P1)

**Goal**: User can view all todo tasks with their status (completed/incomplete)

**Independent Test**: Add multiple tasks then run `python todo_app.py list` to see all tasks with IDs, titles, and completion status

### Implementation for User Story 2

- [X] T014 [P] [US2] Implement list_tasks method in src/services/todo_service.py
- [X] T015 [P] [US2] Implement list command handler in src/cli/main.py with formatted output
- [X] T016 [US2] Handle empty task list case with appropriate message
- [X] T017 [US2] Test view functionality manually by running: `python todo_app.py list`

**Checkpoint**: At this point, User Stories 1 AND 2 should both work independently

---

## Phase 5: User Story 3 - Mark Task as Completed (Priority: P2)

**Goal**: User can mark tasks as completed using their identifier

**Independent Test**: Add a task, mark it as completed using its ID, verify status change with list command

### Implementation for User Story 3

- [X] T018 [P] [US3] Implement complete_task method in src/services/todo_service.py
- [X] T019 [P] [US3] Implement complete command handler in src/cli/main.py
- [X] T020 [US3] Add validation for task existence in src/lib/utils.py
- [X] T021 [US3] Test complete functionality manually by running: `python todo_app.py complete 1`

**Checkpoint**: All user stories should now be independently functional

---

## Phase 6: User Story 4 - Update Task Title (Priority: P3)

**Goal**: User can update the title of an existing task using its identifier

**Independent Test**: Add a task, update its title using its ID, verify change with list command

### Implementation for User Story 4

- [X] T022 [P] [US4] Implement update_task method in src/services/todo_service.py
- [X] T023 [P] [US4] Implement update command handler in src/cli/main.py
- [X] T024 [US4] Add validation for empty new titles in src/lib/utils.py
- [X] T025 [US4] Test update functionality manually by running: `python todo_app.py update 1 "New title"`

---

## Phase 7: User Story 5 - Delete Task (Priority: P3)

**Goal**: User can delete tasks from the todo list using their identifier

**Independent Test**: Add a task, delete it using its ID, verify it no longer appears in list

### Implementation for User Story 5

- [X] T026 [P] [US5] Implement delete_task method in src/services/todo_service.py
- [X] T027 [P] [US5] Implement delete command handler in src/cli/main.py
- [X] T028 [US5] Add validation for task existence in src/lib/utils.py
- [X] T029 [US5] Test delete functionality manually by running: `python todo_app.py delete 1`

---

## Phase 8: Polish & Cross-Cutting Concerns

**Purpose**: Improvements that affect multiple user stories

- [X] T030 [P] Add help command and documentation in src/cli/main.py
- [X] T031 Add error handling for invalid command arguments
- [X] T032 Implement exit codes per contract specification (0=success, 1=general error, 2=usage error)
- [X] T033 [P] Add support for 'ls' as alias for 'list' command
- [X] T034 Test all commands together and validate error scenarios
- [X] T035 Run quickstart.md validation scenarios

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies - can start immediately
- **Foundational (Phase 2)**: Depends on Setup completion - BLOCKS all user stories
- **User Stories (Phase 3+)**: All depend on Foundational phase completion
  - User stories can then proceed in parallel (if staffed)
  - Or sequentially in priority order (P1 → P2 → P3)
- **Polish (Final Phase)**: Depends on all desired user stories being complete

### User Story Dependencies

- **User Story 1 (P1)**: Can start after Foundational (Phase 2) - No dependencies on other stories
- **User Story 2 (P2)**: Can start after Foundational (Phase 2) - May integrate with US1 but should be independently testable
- **User Story 3 (P3)**: Can start after Foundational (Phase 2) - May integrate with US1/US2 but should be independently testable
- **User Story 4 (P4)**: Can start after Foundational (Phase 2) - May integrate with US1/US2/US3 but should be independently testable
- **User Story 5 (P5)**: Can start after Foundational (Phase 2) - May integrate with US1/US2/US3/US4 but should be independently testable

### Within Each User Story

- Core implementation before integration
- Story complete before moving to next priority

### Parallel Opportunities

- All Setup tasks marked [P] can run in parallel
- All Foundational tasks marked [P] can run in parallel (within Phase 2)
- Once Foundational phase completes, all user stories can start in parallel (if team capacity allows)
- Models within a story marked [P] can run in parallel
- Different user stories can be worked on in parallel by different team members

---

## Parallel Example: User Story 1

```bash
# Launch all components for User Story 1 together:
Task: "Implement add_task method in src/services/todo_service.py"
Task: "Implement add command handler in src/cli/main.py"
```

---

## Implementation Strategy

### MVP First (User Story 1 Only)

1. Complete Phase 1: Setup
2. Complete Phase 2: Foundational (CRITICAL - blocks all stories)
3. Complete Phase 3: User Story 1
4. **STOP and VALIDATE**: Test User Story 1 independently
5. Deploy/demo if ready

### Incremental Delivery

1. Complete Setup + Foundational → Foundation ready
2. Add User Story 1 → Test independently → Deploy/Demo (MVP!)
3. Add User Story 2 → Test independently → Deploy/Demo
4. Add User Story 3 → Test independently → Deploy/Demo
5. Add User Story 4 → Test independently → Deploy/Demo
6. Add User Story 5 → Test independently → Deploy/Demo
7. Each story adds value without breaking previous stories

### Parallel Team Strategy

With multiple developers:

1. Team completes Setup + Foundational together
2. Once Foundational is done:
   - Developer A: User Story 1
   - Developer B: User Story 2
   - Developer C: User Story 3
   - Developer D: User Story 4
   - Developer E: User Story 5
3. Stories complete and integrate independently

---

## Notes

- [P] tasks = different files, no dependencies
- [Story] label maps task to specific user story for traceability
- Each user story should be independently completable and testable
- Commit after each task or logical group
- Stop at any checkpoint to validate story independently
- Avoid: vague tasks, same file conflicts, cross-story dependencies that break independence
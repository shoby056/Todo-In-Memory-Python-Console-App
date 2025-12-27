---

description: "Task list for The Evolution of Todo – In-Memory Python Console Application"
---

# Tasks: The Evolution of Todo – In-Memory Python Console Application

**Input**: Design documents from `/specs/001-todo-cli-app/`
**Prerequisites**: plan.md (required), spec.md (required for user stories), research.md, data-model.md, contracts/

**Tests**: Tests are included based on the specification requirements.

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3)
- Include exact file paths in descriptions

## Path Conventions

- **Single project**: `src/`, `tests/` at repository root
- Paths shown below assume single project - adjust based on plan.md structure

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure

- [x] T001 Create project structure per implementation plan in src/
- [x] T002 [P] Initialize Python project with proper requirements
- [x] T003 [P] Create src directory structure with placeholder files

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

- [x] T004 Create Todo data model in src/todo.py based on data-model.md
- [x] T005 [P] Create in-memory storage module in src/storage.py
- [x] T006 Create CLI interface module in src/cli.py
- [x] T007 Create main application entry point in src/main.py
- [x] T008 Create basic tests directory structure in tests/

**Checkpoint**: Foundation ready - user story implementation can now begin in parallel

---

## Phase 3: User Story 1 - Add Todo (Priority: P1) 🎯 MVP

**Goal**: Enable users to add a new todo with a title and description to track their tasks

**Independent Test**: User can successfully add a new todo item with a unique ID, title, and description, and verify it appears in the todo list.

### Tests for User Story 1 ⚠️

> **NOTE: Write these tests FIRST, ensure they FAIL before implementation**

- [x] T009 [P] [US1] Unit test for Todo model creation in tests/unit/test_todo.py
- [x] T010 [P] [US1] Contract test for add todo functionality in tests/contract/test_add_todo.py
- [x] T011 [US1] Integration test for add todo flow in tests/integration/test_add_todo_flow.py

### Implementation for User Story 1

- [x] T012 [P] [US1] Implement Todo class with id, title, description, completed attributes in src/todo.py
- [x] T013 [US1] Implement add_todo method in src/storage.py
- [x] T014 [US1] Implement add_todo functionality in CLI interface in src/cli.py
- [x] T015 [US1] Add menu option for adding todos in src/cli.py
- [x] T016 [US1] Implement input validation for required title field in src/cli.py
- [x] T017 [US1] Add error handling for empty title in src/cli.py
- [x] T018 [US1] Add unique ID generation in src/storage.py
- [x] T019 [US1] Test complete add todo functionality in src/main.py

**Checkpoint**: At this point, User Story 1 should be fully functional and testable independently

---

## Phase 4: User Story 2 - View Todos (Priority: P1)

**Goal**: Enable users to view all their todos with status indicators to see what tasks they need to complete

**Independent Test**: User can view a list of all todos with their IDs, titles, descriptions, and completion status clearly displayed.

### Tests for User Story 2 ⚠️

- [x] T020 [P] [US2] Contract test for view todos functionality in tests/contract/test_view_todos.py
- [x] T021 [US2] Integration test for view todos flow in tests/integration/test_view_todos_flow.py

### Implementation for User Story 2

- [x] T022 [P] [US2] Implement get_all_todos method in src/storage.py
- [x] T023 [US2] Implement view_todos functionality in CLI interface in src/cli.py
- [x] T024 [US2] Add menu option for viewing todos in src/cli.py
- [x] T025 [US2] Implement proper display format for todos in src/cli.py
- [x] T026 [US2] Add handling for empty todo list case in src/cli.py
- [x] T027 [US2] Test complete view todos functionality in src/main.py

**Checkpoint**: At this point, User Stories 1 AND 2 should both work independently

---

## Phase 5: User Story 3 - Mark Complete / Incomplete (Priority: P2)

**Goal**: Enable users to mark a todo as complete or incomplete to track their progress

**Independent Test**: User can select a specific todo by ID and change its completion status from complete to incomplete or vice versa.

### Tests for User Story 3 ⚠️

- [x] T028 [P] [US3] Contract test for mark complete/incomplete functionality in tests/contract/test_mark_status.py
- [x] T029 [US3] Integration test for mark complete/incomplete flow in tests/integration/test_mark_status_flow.py

### Implementation for User Story 3

- [x] T030 [P] [US3] Implement update_todo_status method in src/storage.py
- [x] T031 [US3] Implement mark_complete_incomplete functionality in CLI interface in src/cli.py
- [x] T032 [US3] Add menu option for marking todos as complete/incomplete in src/cli.py
- [x] T033 [US3] Implement ID validation for mark status operations in src/storage.py
- [x] T034 [US3] Add error handling for non-existent IDs in src/cli.py
- [x] T035 [US3] Test complete mark status functionality in src/main.py

**Checkpoint**: At this point, User Stories 1, 2, AND 3 should all work independently

---

## Phase 6: User Story 4 - Update Todo (Priority: P3)

**Goal**: Enable users to update a todo's title and description to modify task details as needed

**Independent Test**: User can select a specific todo by ID and update its title and/or description.

### Tests for User Story 4 ⚠️

- [x] T036 [P] [US4] Contract test for update todo functionality in tests/contract/test_update_todo.py
- [x] T037 [US4] Integration test for update todo flow in tests/integration/test_update_todo_flow.py

### Implementation for User Story 4

- [x] T038 [P] [US4] Implement update_todo method in src/storage.py
- [x] T039 [US4] Implement update_todo functionality in CLI interface in src/cli.py
- [x] T040 [US4] Add menu option for updating todos in src/cli.py
- [x] T041 [US4] Implement input validation for updated title field in src/cli.py
- [x] T042 [US4] Add error handling for non-existent IDs in src/cli.py
- [x] T043 [US4] Test complete update functionality in src/main.py

**Checkpoint**: At this point, User Stories 1-4 should all work independently

---

## Phase 7: User Story 5 - Delete Todo (Priority: P3)

**Goal**: Enable users to delete a todo by its unique ID to remove tasks they no longer need

**Independent Test**: User can select a specific todo by ID and permanently remove it from the list.

### Tests for User Story 5 ⚠️

- [x] T044 [P] [US5] Contract test for delete todo functionality in tests/contract/test_delete_todo.py
- [x] T045 [US5] Integration test for delete todo flow in tests/integration/test_delete_todo_flow.py

### Implementation for User Story 5

- [x] T046 [P] [US5] Implement delete_todo method in src/storage.py
- [x] T047 [US5] Implement delete_todo functionality in CLI interface in src/cli.py
- [x] T048 [US5] Add menu option for deleting todos in src/cli.py
- [x] T049 [US5] Add confirmation prompt for deletion in src/cli.py
- [x] T050 [US5] Add error handling for non-existent IDs in src/cli.py
- [x] T051 [US5] Test complete delete functionality in src/main.py

**Checkpoint**: All user stories should now be independently functional

---

## Phase 8: Polish & Cross-Cutting Concerns

**Purpose**: Improvements that affect multiple user stories

- [x] T052 [P] Add comprehensive error handling across all modules
- [x] T053 [P] Add input validation for all user inputs
- [x] T054 [P] Add user-friendly error messages following contract specifications
- [x] T055 [P] Add proper formatting for all CLI output
- [x] T056 [P] Add graceful exit functionality in src/main.py
- [x] T057 [P] Add documentation to all modules
- [x] T058 [P] Add additional unit tests for edge cases in tests/unit/
- [x] T059 [P] Add end-to-end integration tests in tests/integration/
- [x] T060 [P] Run quickstart.md validation to ensure all functionality works as described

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
- **User Story 2 (P1)**: Can start after Foundational (Phase 2) - May integrate with US1 but should be independently testable
- **User Story 3 (P2)**: Can start after Foundational (Phase 2) - May integrate with US1/US2 but should be independently testable
- **User Story 4 (P3)**: Can start after Foundational (Phase 2) - May integrate with US1/US2/US3 but should be independently testable
- **User Story 5 (P3)**: Can start after Foundational (Phase 2) - May integrate with US1/US2/US3/US4 but should be independently testable

### Within Each User Story

- Tests (if included) MUST be written and FAIL before implementation
- Models before services
- Services before endpoints
- Core implementation before integration
- Story complete before moving to next priority

### Parallel Opportunities

- All Setup tasks marked [P] can run in parallel
- All Foundational tasks marked [P] can run in parallel (within Phase 2)
- Once Foundational phase completes, all user stories can start in parallel (if team capacity allows)
- All tests for a user story marked [P] can run in parallel
- Models within a story marked [P] can run in parallel
- Different user stories can be worked on in parallel by different team members

---

## Parallel Example: User Story 1

```bash
# Launch all tests for User Story 1 together:
T009 [P] [US1] Unit test for Todo model creation in tests/unit/test_todo.py
T010 [P] [US1] Contract test for add todo functionality in tests/contract/test_add_todo.py
T011 [US1] Integration test for add todo flow in tests/integration/test_add_todo_flow.py

# Launch all implementation tasks for User Story 1 together:
T012 [P] [US1] Implement Todo class with id, title, description, completed attributes in src/todo.py
T013 [US1] Implement add_todo method in src/storage.py
T014 [US1] Implement add_todo functionality in CLI interface in src/cli.py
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
- Verify tests fail before implementing
- Commit after each task or logical group
- Stop at any checkpoint to validate story independently
- Avoid: vague tasks, same file conflicts, cross-story dependencies that break independence
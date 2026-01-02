# Tasks: Add Task

**Input**: Design documents from `/specs/001_add_task.md`
**Prerequisites**: plan.md (required), spec.md (required for user stories), research.md, data-model.md, contracts/

**Tests**: The examples below include test tasks. Tests are OPTIONAL - only include them if explicitly requested in the feature specification.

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

## Task Breakdown

### Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure

- [ ] T001 Create project structure per implementation plan
- [ ] T002 Initialize Python 3.13 project with necessary dependencies
- [ ] T003 [P] Configure linting and formatting tools

---

### Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

Examples of foundational tasks (adjust based on your project):

- [ ] T004 Create in-memory task collection framework
- [ ] T005 [P] Implement unique identifier generation mechanism
- [ ] T006 [P] Setup basic CLI framework structure
- [ ] T007 Create base Task model with validation framework
- [ ] T008 Configure error handling and logging infrastructure
- [ ] T009 Setup environment configuration management

**Checkpoint**: Foundation ready - user story implementation can now begin in parallel

---

### Phase 3: User Story 1 - Add a New Task (Priority: P1) 🎯 MVP

**Goal**: Enable users to add a new task with a title and optional description to track items during their session.

**Independent Test**: Can be fully tested by entering the add task command with a title and verifying that a new task appears in the task list with a unique identifier and incomplete status.

### Tests for User Story 1 (OPTIONAL - only if tests requested) ⚠️

> **NOTE: Write these tests FIRST, ensure they FAIL before implementation**

- [ ] T010 [P] [US1] Contract test for add task endpoint in tests/contract/test_add_task.py
- [ ] T011 [P] [US1] Integration test for add task user journey in tests/integration/test_add_task.py

### Implementation for User Story 1

- [ ] T012 [P] [US1] Create Task model in src/models/task.py (depends on T007)
- [ ] T013 [P] [US1] Create TaskService in src/services/task_service.py (depends on T012, T004)
- [ ] T014 [US1] Implement add_task method in src/services/task_service.py (depends on T013)
- [ ] T015 [US1] Implement unique ID generation in src/services/task_service.py (depends on T005)
- [ ] T016 [US1] Add validation and error handling for empty titles in src/services/task_service.py (depends on T014)
- [ ] T017 [US1] Add CLI command for adding tasks in src/cli/cli_interface.py (depends on T013)

**Checkpoint**: At this point, User Story 1 should be fully functional and testable independently

---

### Phase 4: User Story 2 - Add Task with Description (Priority: P2)

**Goal**: Enhance the basic add functionality by allowing users to optionally add a description when creating a task to include additional details about what needs to be done.

**Independent Test**: Can be tested by adding a task with both title and description and verifying both fields are stored correctly.

### Tests for User Story 2 (OPTIONAL - only if tests requested) ⚠️

- [ ] T018 [P] [US2] Contract test for add task with description endpoint in tests/contract/test_add_task_desc.py
- [ ] T019 [P] [US2] Integration test for add task with description user journey in tests/integration/test_add_task_desc.py

### Implementation for User Story 2

- [ ] T020 [P] [US2] Update Task model to support optional description in src/models/task.py (depends on T012)
- [ ] T021 [US2] Update TaskService to handle description parameter in src/services/task_service.py (depends on T020)
- [ ] T022 [US2] Update CLI command to accept description parameter in src/cli/cli_interface.py (depends on T021)
- [ ] T023 [US2] Integrate with User Story 1 components (if needed)

**Checkpoint**: At this point, User Stories 1 AND 2 should both work independently

---

### Phase 5: User Story 3 - Handle Invalid Input (Priority: P3)

**Goal**: Ensure robust error handling and good user experience when users make mistakes by providing clear feedback when they enter invalid task information.

**Independent Test**: Can be tested by attempting to add tasks with invalid input and verifying appropriate error messages.

### Tests for User Story 3 (OPTIONAL - only if tests requested) ⚠️

- [ ] T024 [P] [US3] Contract test for invalid input handling in tests/contract/test_invalid_input.py
- [ ] T025 [P] [US3] Integration test for error message display in tests/integration/test_error_handling.py

### Implementation for User Story 3

- [ ] T026 [P] [US3] Enhance Task model validation for whitespace-only titles in src/models/task.py
- [ ] T027 [US3] Implement detailed error handling in src/services/task_service.py (depends on T026)
- [ ] T028 [US3] Update CLI to display clear error messages in src/cli/cli_interface.py (depends on T027)

**Checkpoint**: All user stories should now be independently functional

---

[Add more user story phases as needed, following the same pattern]

---

### Phase N: Polish & Cross-Cutting Concerns

**Purpose**: Improvements that affect multiple user stories

- [ ] TXXX [P] Documentation updates in docs/
- [ ] TXXX Code cleanup and refactoring
- [ ] TXXX Performance optimization across all stories
- [ ] TXXX [P] Additional unit tests (if requested) in tests/unit/
- [ ] TXXX Security hardening
- [ ] TXXX Run quickstart.md validation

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

## Parallel Example: User Story 1

```bash
# Launch all tests for User Story 1 together (if tests requested):
Task: "Contract test for add task endpoint in tests/contract/test_add_task.py"
Task: "Integration test for add task user journey in tests/integration/test_add_task.py"

# Launch all models for User Story 1 together:
Task: "Create Task model in src/models/task.py"
Task: "Create TaskService in src/services/task_service.py"
```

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
5. Each story adds value without breaking previous stories

### Parallel Team Strategy

With multiple developers:

1. Team completes Setup + Foundational together
2. Once Foundational is done:
   - Developer A: User Story 1
   - Developer B: User Story 2
   - Developer C: User Story 3
3. Stories complete and integrate independently

## Notes

- [P] tasks = different files, no dependencies
- [Story] label maps task to specific user story for traceability
- Each user story should be independently completable and testable
- Verify tests fail before implementing
- Commit after each task or logical group
- Stop at any checkpoint to validate story independently
- Avoid: vague tasks, same file conflicts, cross-story dependencies that break independence

## Preconditions

- Python 3.13 environment is set up
- Project structure has been initialized
- Basic CLI framework is in place
- In-memory storage mechanism is available
- Task model with basic validation is implemented

## Postconditions

- Users can add tasks with titles via the CLI
- Tasks are stored in memory with unique identifiers
- Tasks have default "incomplete" status
- Optional descriptions can be added to tasks
- Invalid input is handled with clear error messages
- All user stories are independently testable and functional

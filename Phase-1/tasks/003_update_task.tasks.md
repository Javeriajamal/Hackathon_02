# Tasks: Update Task

**Input**: Design documents from `/specs/003_update_task.md`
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

### Phase 3: User Story 1 - Update Task Title (Priority: P1) 🎯 MVP

**Goal**: Enable users to update the title of an existing task so that they can correct or modify the task name if they made an error or need to clarify it.

**Independent Test**: Can be fully tested by adding a task, updating its title, and verifying the change is reflected when viewing the task list.

### Tests for User Story 1 (OPTIONAL - only if tests requested) ⚠️

> **NOTE: Write these tests FIRST, ensure they FAIL before implementation**

- [ ] T010 [P] [US1] Contract test for update task title endpoint in tests/contract/test_update_task_title.py
- [ ] T011 [P] [US1] Integration test for update task title user journey in tests/integration/test_update_task_title.py

### Implementation for User Story 1

- [ ] T012 [P] [US1] Update Task model to support title updates in src/models/task.py (depends on T007)
- [ ] T013 [P] [US1] Create TaskService method for finding tasks by ID in src/services/task_service.py (depends on T004, T012)
- [ ] T014 [US1] Implement update_task_title method in src/services/task_service.py (depends on T013)
- [ ] T015 [US1] Add validation for non-empty titles in src/services/task_service.py (depends on T014)
- [ ] T016 [US1] Add error handling for invalid task IDs in src/services/task_service.py (depends on T014)
- [ ] T017 [US1] Add CLI command for updating task title in src/cli/cli_interface.py (depends on T013)
- [ ] T018 [US1] Implement input collection for new title in src/cli/cli_interface.py (depends on T017)

**Checkpoint**: At this point, User Story 1 should be fully functional and testable independently

---

### Phase 4: User Story 2 - Update Task Description (Priority: P2)

**Goal**: Enable users to update the description of an existing task so that they can add more details or modify the information about what needs to be done.

**Independent Test**: Can be tested by adding a task with or without a description, updating the description, and verifying the change is reflected.

### Tests for User Story 2 (OPTIONAL - only if tests requested) ⚠️

- [ ] T019 [P] [US2] Contract test for update task description endpoint in tests/contract/test_update_task_desc.py
- [ ] T020 [P] [US2] Integration test for update task description user journey in tests/integration/test_update_task_desc.py

### Implementation for User Story 2

- [ ] T021 [P] [US2] Update Task model to support description updates in src/models/task.py (depends on T012)
- [ ] T022 [US2] Update TaskService to handle description updates in src/services/task_service.py (depends on T021)
- [ ] T023 [US2] Implement update_task_description method in src/services/task_service.py (depends on T022)
- [ ] T024 [US2] Update CLI command to accept description parameter in src/cli/cli_interface.py (depends on T023)
- [ ] T025 [US2] Implement input collection for new description in src/cli/cli_interface.py (depends on T024)
- [ ] T026 [US2] Integrate with User Story 1 components (if needed)

**Checkpoint**: At this point, User Stories 1 AND 2 should both work independently

---

### Phase 5: User Story 3 - Update Task Title and Description (Priority: P3)

**Goal**: Enable users to update both the title and description of a task simultaneously so that they can make comprehensive changes efficiently.

**Independent Test**: Can be tested by updating both title and description of a task and verifying both changes are reflected.

### Tests for User Story 3 (OPTIONAL - only if tests requested) ⚠️

- [ ] T027 [P] [US3] Contract test for update task title and description endpoint in tests/contract/test_update_both.py
- [ ] T028 [P] [US3] Integration test for simultaneous title and description update in tests/integration/test_update_both.py

### Implementation for User Story 3

- [ ] T029 [P] [US3] Update Task model to support simultaneous updates in src/models/task.py (depends on T021)
- [ ] T030 [US3] Update TaskService to handle simultaneous title and description updates in src/services/task_service.py (depends on T029)
- [ ] T031 [US3] Implement update_task method for both fields in src/services/task_service.py (depends on T030)
- [ ] T032 [US3] Update CLI to support updating both title and description simultaneously in src/cli/cli_interface.py (depends on T031)
- [ ] T033 [US3] Preserve task identity and status during updates in src/services/task_service.py (depends on T031)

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
Task: "Contract test for update task title endpoint in tests/contract/test_update_task_title.py"
Task: "Integration test for update task title user journey in tests/integration/test_update_task_title.py"

# Launch all models for User Story 1 together:
Task: "Update Task model to support title updates in src/models/task.py"
Task: "Create TaskService method for finding tasks by ID in src/services/task_service.py"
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
- Tasks can be added to the system (Add Task feature implemented)
- Tasks can be listed (List Task feature implemented)

## Postconditions

- Users can update task titles via the CLI update command
- Users can update task descriptions via the CLI update command
- Users can update both title and description simultaneously
- Task unique identifiers remain unchanged during updates
- Task completion status remains unchanged during updates
- Invalid inputs (empty titles) are rejected with clear error messages
- Non-existent tasks cannot be updated with appropriate error messages
- All user stories are independently testable and functional